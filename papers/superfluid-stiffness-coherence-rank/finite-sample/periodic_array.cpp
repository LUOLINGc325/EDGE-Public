#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

constexpr double tau = 6.283185307179586476925286766559;

struct Spin {
    double x = 0.0;
    double y = 0.0;
};

double dot(Spin a, Spin b) {
    return a.x * b.x + a.y * b.y;
}

double sine_difference(Spin a, Spin b) {
    return a.y * b.x - a.x * b.y;
}

void add_scaled(Spin& sum, Spin a, double scale) {
    sum.x += scale * a.x;
    sum.y += scale * a.y;
}

struct Observations {
    double cx = 0.0;
    double cy = 0.0;
    double jx2 = 0.0;
    double jy2 = 0.0;
    double q0 = 0.0;
    double q1 = 0.0;

    void add(const Observations& value) {
        cx += value.cx;
        cy += value.cy;
        jx2 += value.jx2;
        jy2 += value.jy2;
        q0 += value.q0;
        q1 += value.q1;
    }

    void write_means(int samples) const {
        std::cout << cx / samples << ',' << cy / samples << ','
                  << jx2 / samples << ',' << jy2 / samples << ','
                  << q0 / samples << ',' << q1 / samples;
    }
};

class Array {
public:
    Array(int length, double g, double temperature, uint64_t seed, bool hot, bool aligned)
        : L(length), area(L * L), count(2 * area), random(seed),
          spins(count), neighbor(count), twice_beta(count), line_energy(count), projection(count), visited(count),
          cluster(count), cos_k(L), sin_k(L) {
        for (int j = 0; j < L; ++j) {
            cos_k[j] = std::cos(tau * j / L);
            sin_k[j] = std::sin(tau * j / L);
        }
        for (int y = 0; y < L; ++y) {
            for (int x = 0; x < L; ++x) {
                const int i = y * L + x;
                constexpr double strong = 32.0 / 17.0;
                constexpr double weak = 2.0 / 17.0;
                constexpr double leakage = 1.0 / 16.0;
                const bool same_parity = (x % 2) == (y % 2);
                const double junction = g * (same_parity == aligned ? 1.0 : leakage);
                line_energy[i] = y % 2 == 0 ? strong : weak;
                line_energy[area + i] = x % 2 == 0 ? strong : weak;
                for (const int vertex : {i, area + i}) {
                    const double along = 2.0 * line_energy[vertex] / temperature;
                    twice_beta[vertex] = {along, along, 2.0 * junction / temperature};
                }
                neighbor[i] = {y * L + (x + 1) % L, y * L + (x + L - 1) % L, area + i};
                neighbor[area + i] = {area + ((y + 1) % L) * L + x,
                                      area + ((y + L - 1) % L) * L + x, i};
            }
        }
        for (Spin& spin : spins) {
            spin = hot ? direction() : Spin{1.0, 0.0};
        }
    }

    int move() {
        ++epoch;
        const Spin normal = direction();
        const int seed = uniform_vertex();
        projection[seed] = dot(spins[seed], normal);
        visited[seed] = epoch;
        cluster[0] = seed;
        int size = 1;
        // Each undirected edge is tested when its first endpoint is processed,
        // provided the other endpoint is still outside the cluster.
        for (int next = 0; next < size; ++next) {
            const int i = cluster[next];
            const double p = projection[i];
            for (int bond = 0; bond < 3; ++bond) {
                const int j = neighbor[i][bond];
                const double coupling = twice_beta[i][bond];
                if (visited[j] == epoch || coupling == 0.0) {
                    continue;
                }
                const double q = dot(spins[j], normal);
                const double product = p * q;
                if (product > 0.0 && uniform() < -std::expm1(-coupling * product)) {
                    visited[j] = epoch;
                    projection[j] = q;
                    cluster[size++] = j;
                }
            }
            add_scaled(spins[i], normal, -2.0 * p);
        }
        return size;
    }

    Observations measure() const {
        double cx = 0.0;
        double cy = 0.0;
        double jx = 0.0;
        double jy = 0.0;
        Spin zero, xcos, xsin, ycos, ysin;
        for (int y = 0; y < L; ++y) {
            for (int x = 0; x < L; ++x) {
                const int i = y * L + x;
                const Spin h = spins[i];
                const Spin v = spins[area + i];
                const Spin h_right = spins[neighbor[i][0]];
                const Spin v_up = spins[neighbor[area + i][0]];
                cx += line_energy[i] * dot(h, h_right);
                cy += line_energy[area + i] * dot(v, v_up);
                jx += line_energy[i] * sine_difference(h, h_right);
                jy += line_energy[area + i] * sine_difference(v, v_up);

                const Spin cell{h.x + v.x, h.y + v.y};
                add_scaled(zero, cell, 1.0);
                add_scaled(xcos, cell, cos_k[x]);
                add_scaled(xsin, cell, sin_k[x]);
                add_scaled(ycos, cell, cos_k[y]);
                add_scaled(ysin, cell, sin_k[y]);
            }
        }
        return {cx / area, cy / area, jx * jx / area, jy * jy / area,
                dot(zero, zero) / count,
                (dot(xcos, xcos) + dot(xsin, xsin) +
                 dot(ycos, ycos) + dot(ysin, ysin)) / (2 * count)};
    }

    void check_norms() const {
        for (Spin spin : spins) {
            if (!(std::abs(dot(spin, spin) - 1.0) < 1e-8)) {
                throw std::runtime_error("spin norm drift exceeds tolerance");
            }
        }
    }

    int spin_count() const {
        return count;
    }

private:
    int L;
    int area;
    int count;
    std::mt19937_64 random;
    std::vector<Spin> spins;
    std::vector<std::array<int, 3>> neighbor;
    std::vector<std::array<double, 3>> twice_beta;
    std::vector<double> line_energy;
    std::vector<double> projection;
    std::vector<uint64_t> visited;
    std::vector<int> cluster;
    std::vector<double> cos_k;
    std::vector<double> sin_k;
    uint64_t epoch = 0;

    double uniform() {
        return static_cast<double>(random() >> 11) * 0x1.0p-53;
    }

    Spin direction() {
        const double angle = tau * uniform();
        return {std::cos(angle), std::sin(angle)};
    }

    int uniform_vertex() {
        const uint64_t bound = count;
        const uint64_t threshold = -bound % bound;
        uint64_t sample;
        do {
            sample = random();
        } while (sample < threshold);
        return static_cast<int>(sample % bound);
    }
};

int main(int argc, char** argv) {
    try {
        if (argc < 7) {
            throw std::invalid_argument("expected pilot|chain g L t seed aligned|shifted [hot stride burn samples]");
        }
        const std::string mode = argv[1];
        const double g = std::stod(argv[2]);
        const int length = std::stoi(argv[3]);
        const double t = std::stod(argv[4]);
        const uint64_t seed = std::stoull(argv[5]);
        const std::string pattern = argv[6];
        if (pattern != "aligned" && pattern != "shifted") {
            throw std::invalid_argument("unknown periodic crossing pattern");
        }
        const bool aligned = pattern == "aligned";
        if (!(g >= 0.0 && std::isfinite(g) && t > 0.0 && std::isfinite(t)) ||
            length < 4 || length % 2 != 0 || length > 4096) {
            throw std::invalid_argument("expected g >= 0, t > 0 and even L in [4,4096]");
        }

        std::cout << std::setprecision(12);
        if (mode == "pilot" && argc == 7) {
            Array system(length, g, t, seed, true, aligned);
            const int count = system.spin_count();
            int64_t visited = 0;
            while (visited < 100LL * count) {
                visited += system.move();
            }
            visited = 0;
            int64_t moves = 0;
            while (visited < 75LL * count || moves < 256) {
                visited += system.move();
                ++moves;
            }
            const int64_t work = (2LL * count * moves + visited - 1) / visited;
            std::cout << work << '\n';
            return 0;
        }

        if ((mode != "chain" && mode != "warm-chain") || argc != 11) {
            throw std::invalid_argument("expected chain g L t seed pattern hot stride burn samples");
        }
        const bool hot = std::string(argv[7]) == "1";
        const int stride = std::stoi(argv[8]);
        const int burn = std::stoi(argv[9]);
        const int samples = std::stoi(argv[10]);
        if (stride < 1 || burn < 0 || samples < 2 || samples % 2 != 0) {
            throw std::invalid_argument("expected positive stride, nonnegative burn and positive even samples");
        }

        Array system(length, g, t, seed, hot, aligned);
        if (mode == "warm-chain") {
            // Calibrate burn-in on this chain. A hot seed can spend many moves
            // in microscopic clusters before reaching the pilot's cluster scale.
            int64_t visited_during_warmup = 0;
            const int64_t visit_target = 350LL * system.spin_count();
            while (visited_during_warmup < visit_target) {
                visited_during_warmup += system.move();
            }
        }
        for (int block = 0; block < burn; ++block) {
            for (int update = 0; update < stride; ++update) {
                system.move();
            }
        }

        Observations full, first;
        int64_t processed = 0;
        for (int sample = 0; sample < samples; ++sample) {
            for (int update = 0; update < stride; ++update) {
                processed += system.move();
            }
            const Observations value = system.measure();
            full.add(value);
            if (sample < samples / 2) {
                first.add(value);
            }
        }
        system.check_norms();
        full.write_means(samples);
        std::cout << ',';
        first.write_means(samples / 2);
        std::cout << ',' << processed / (static_cast<double>(samples) * stride) << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
