// Run with Node.js: node certify-trimer.mjs > trimer-certificate.json
// No dependencies. All finite-size evidence below is certified using BigInt arithmetic.
// Binary64 diagonalization selects only starting probes for the exact inertia check.
// The output contains each spin and layer-charge block at every charge-sector bound.

// The six projected sites are ordered (rung, layer); up precedes down at each site.
const ENERGY_DEN = 10_000_000_000n;
const RUNGS = 3;
const SITES = 2 * RUNGS;
const SITE_MASK = 0b010101010101;

function requireTrue(ok, message) {
  if (!ok) throw new Error(message);
}

function bits(mask) {
  let n = 0;
  while (mask) {
    mask &= mask - 1;
    n++;
  }
  return n;
}

function occupied(mask, site) {
  return (mask >> (2 * site)) & 3;
}

function rungSite(rung, layer) {
  return 2 * rung + layer;
}

function enumerateBlocks() {
  const byKey = new Map();
  for (let mask = 0; mask < 1 << (2 * SITES); mask++) {
    if ((mask & (mask >> 1) & SITE_MASK) !== 0) continue;
    let D = 0;
    for (let r = 0; r < RUNGS; r++) {
      D += Number(occupied(mask, rungSite(r, 0)) !== 0);
      D -= Number(occupied(mask, rungSite(r, 1)) !== 0);
    }
    const twiceSz = bits(mask & SITE_MASK) - bits(mask & (SITE_MASK << 1));
    const key = D + "," + twiceSz;
    if (!byKey.has(key)) byKey.set(key, {D, twiceSz, masks: []});
    byKey.get(key).masks.push(mask);
  }
  const blocks = Array.from(byKey.values());
  requireTrue(blocks.reduce((n, b) => n + b.masks.length, 0) === 3 ** SITES, "Hilbert dimension");
  return blocks.sort((a, b) => a.D - b.D || a.twiceSz - b.twiceSz);
}

// A one-body operation has sign (-1)^(number of occupied earlier orbitals).
// Reject forbidden intermediate states, including double occupancy.
function applyFermion(mask, orbital, create) {
  const bit = 1 << orbital;
  if (create ? occupied(mask, orbital >> 1) !== 0 : (mask & bit) === 0) return null;
  const sign = bits(mask & (bit - 1)) % 2 === 0 ? 1 : -1;
  return [mask ^ bit, sign];
}

function applyTwo(mask, first, createFirst, second, createSecond) {
  const a = applyFermion(mask, first, createFirst);
  if (!a) return null;
  const b = applyFermion(a[0], second, createSecond);
  return b && [b[0], a[1] * b[1]];
}

function matrixFor(block, model) {
  const {scale, rightSign, densityTilt} = model;
  const {masks} = block;
  const indices = new Map(masks.map((mask, i) => [mask, i]));
  const matrix = masks.map(() => Array(masks.length).fill(0));
  const bonds = [];
  for (let r = 0; r < RUNGS; r++) {
    bonds.push([rungSite(r, 0), rungSite(r, 1), scale / 2, false]);
    if (r + 1 < RUNGS) {
      for (let layer = 0; layer < 2; layer++)
        bonds.push([rungSite(r, layer), rungSite(r + 1, layer), scale / 6, true]);
    }
  }
  for (const [i, mask] of masks.entries()) {
    const connect = (step, weight) => {
      if (!step) return;
      const j = indices.get(step[0]);
      requireTrue(j !== undefined && j !== i, "state left its D,Sz block");
      matrix[i][j] += weight * step[1];
      matrix[j][i] += weight * step[1];
    };
    let middle = 0;
    for (let layer = 0; layer < 2; layer++)
      middle += Number(occupied(mask, rungSite(1, layer)) !== 0);
    const total = bits(mask);
    let diagonal = scale * (total / 4 - middle); // mu=-1/4 and v_middle=-1
    // g O = (1/32)[n_middle - (n_left+n_right)/2], all layer summed.
    if (densityTilt) diagonal += (scale / 64) * (3 * middle - total);
    for (const [a, b, halfJ, allowHopping] of bonds) {
      if (allowHopping) {
        for (const spin of [0, 1]) {
          // Only b -> a here. connect adds the Hermitian conjugate.
          connect(applyTwo(mask, 2*b + spin, false, 2*a + spin, true), -scale);
        }
      }
      const sa = occupied(mask, a), sb = occupied(mask, b);
      if (sa !== 0 && sb !== 0 && sa !== sb) {
        diagonal -= halfJ; // J (Sz_a Sz_b - n_a n_b/4)
        if (sa === 1) {
          // Spin exchange on singly occupied sites is even in each site's fermions.
          connect([mask ^ (3 << (2*a)) ^ (3 << (2*b)), 1], halfJ);
        }
      }
    }
    for (const [r, sourceSign] of [[0, rightSign === 0 ? 0 : 1], [RUNGS - 1, rightSign]]) {
      if (sourceSign === 0) continue;
      const a = 2 * rungSite(r, 0), b = 2 * rungSite(r, 1);
      // -h Delta^dagger, h/sqrt(2) = 1/16, operators act right to left.
      connect(applyTwo(mask, b + 1, true, a, true), -(scale / 16) * sourceSign);
      connect(applyTwo(mask, b, true, a + 1, true), (scale / 16) * sourceSign);
    }
    matrix[i][i] += diagonal;
  }
  return matrix;
}

function lowestEstimate(matrix) {
  const a = matrix.map(row => row.slice());
  const n = a.length;
  // Cyclic Jacobi in binary64 chooses trial abscissae only.
  for (let sweep = 0; sweep < 60; sweep++) {
    let largest = 0;
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) {
      const v = a[p][q];
      largest = Math.max(largest, Math.abs(v));
      if (Math.abs(v) < 1e-12) continue;
      const tau = (a[q][q] - a[p][p]) / (2 * v);
      const t = (tau < 0 ? -1 : 1) / (Math.abs(tau) + Math.hypot(1, tau));
      const c = 1 / Math.hypot(1, t), s = t * c;
      a[p][p] -= t * v;
      a[q][q] += t * v;
      a[p][q] = a[q][p] = 0;
      for (let k = 0; k < n; k++) if (k !== p && k !== q) {
        const ap = a[k][p], aq = a[k][q];
        a[k][p] = a[p][k] = c*ap - s*aq;
        a[k][q] = a[q][k] = s*ap + c*aq;
      }
    }
    if (largest < 1e-12) break;
  }
  return Math.min(...a.map((row, i) => row[i]));
}

function gcd(a, b) {
  if (a < 0n) a = -a;
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

// Count eigenvalues of the physical H strictly below numerator/ENERGY_DEN.
// The input is the integer matrix A=scale*H. Multiply A-xI by the positive
// reduced denominator of x=scale*numerator/ENERGY_DEN.  An integer matrix
// and all its principal submatrices have monic integral characteristic
// polynomials.  Since x is rational and nonintegral, all leading principal
// determinants are nonzero.  Bareiss pivots equal these determinants.
// The signs of successive determinant ratios are the LDL^T inertia signs.
function countBelow(integerMatrix, scale, numerator) {
  const p = BigInt(scale) * numerator;
  const divisor = gcd(p, ENERGY_DEN);
  const xNum = p / divisor, xDen = ENERGY_DEN / divisor;
  requireTrue(xDen > 1n, "abscissa must not be an integer in scaled units");
  const n = integerMatrix.length;
  const a = integerMatrix.map((row, i) => row.map((entry, j) => {
    requireTrue(Number.isInteger(entry), "matrix not integral");
    return BigInt(entry) * xDen - (i === j ? xNum : 0n);
  }));
  let previous = 1n, negatives = 0;
  for (let k = 0; k < n; k++) {
    const pivot = a[k][k];
    requireTrue(pivot !== 0n, "unexpected zero principal determinant");
    if ((pivot < 0n) !== (previous < 0n)) negatives++;
    // Only the upper triangle is read or updated.
    for (let i = k + 1; i < n; i++) {
      const aki = a[k][i];
      for (let j = i; j < n; j++) {
        const value = pivot * a[i][j] - aki * a[k][j];
        requireTrue(value % previous === 0n, "Bareiss division was not exact");
        a[i][j] = value / previous;
      }
    }
    previous = pivot;
  }
  return negatives;
}

function oddBelow(energy) {
  const denominator = Number(ENERGY_DEN);
  return 2n * BigInt(Math.floor((energy * denominator - 1) / 2)) + 1n;
}

function decimal(numerator) {
  const sign = numerator < 0n ? "-" : "";
  const abs = numerator < 0n ? -numerator : numerator;
  return sign + (abs / ENERGY_DEN) + "." + (abs % ENERGY_DEN).toString().padStart(10, "0");
}

function formatInterval([lo, hi]) {
  return [decimal(lo), decimal(hi)];
}

function difference(a, b) {
  return [a[0] - b[1], a[1] - b[0]];
}

// All D and 2Sz sectors are checked, including symmetry-related sectors.
function certifySector(blocks, model, charge) {
  const slices = blocks.filter(block => block.D === charge).map(block => {
    const matrix = matrixFor(block, model);
    return {block, matrix, estimate: lowestEstimate(matrix) / model.scale};
  });
  const guess = Math.min(...slices.map(slice => slice.estimate));
  const lo = oddBelow(guess) - 2n, hi = lo + 6n;
  const inertia = slices.map(({block, matrix}) => [block.twiceSz, matrix.length,
    countBelow(matrix, model.scale, lo), countBelow(matrix, model.scale, hi)]);
  const lowerCount = inertia.reduce((sum, row) => sum + row[2], 0);
  const upperCount = inertia.reduce((sum, row) => sum + row[3], 0);
  requireTrue(lowerCount === 0 && upperCount > 0, "floating trial failed exact verification");
  return {interval: [lo, hi], inertia};
}

function certifyModel(blocks, model) {
  const byD = new Map();
  for (let d = -RUNGS; d <= RUNGS; d++) byD.set(d, certifySector(blocks, model, d));
  return byD;
}

function shifted(interval, d, bTicks) {
  return interval.map(value => value - BigInt(d) * bTicks);
}

function groundAt(byD, bTicks) {
  const lines = [...byD].map(([D, sector]) => ({
    D, interval: shifted(sector.interval, D, bTicks)
  }));
  const winner = lines.find(a => lines.every(b => a.D === b.D || a.interval[1] < b.interval[0]));
  requireTrue(winner !== undefined, "could not isolate minimizing charge at b=" + decimal(bTicks));
  return winner;
}

function sourceBoundary(phase0, phasePi) {
  const maxB = 3n * ENERGY_DEN / 4n;
  for (const spectrum of [phase0, phasePi]) {
    // On [0,3/4] each excluded line minus the chosen comparison line is
    // affine and smallest at the endpoint indicated below.
    for (let d = -RUNGS; d < 0; d++)
      requireTrue(spectrum.get(d).interval[0] > spectrum.get(0).interval[1], "negative D can compete");
    for (let d = 2; d <= RUNGS; d++)
      requireTrue(shifted(spectrum.get(d).interval, d, maxB)[0] >
        shifted(spectrum.get(1).interval, 1, maxB)[1], "D>=2 can compete");
  }
  const piSwitch = difference(phasePi.get(1).interval, phasePi.get(0).interval);
  const signZero = difference(phasePi.get(1).interval, phase0.get(0).interval);
  const zeroSwitch = difference(phase0.get(1).interval, phase0.get(0).interval);
  requireTrue(0n < piSwitch[0] && piSwitch[1] < signZero[0] &&
    signZero[1] < zeroSwitch[0] && zeroSwitch[1] < maxB, "misordered crossings");
  return {
    domain_b: ["0", "3/4"],
    E_pi_switch_D0_to_D1: formatInterval(piSwitch),
    unique_zero_E_pi_minus_E_0: formatInterval(signZero),
    E_0_switch_D0_to_D1: formatInterval(zeroSwitch),
    slopes_of_E_pi_minus_E_0_on_three_open_segments: [0, -1, 0]
  };
}

function certificate() {
  const blocks = enumerateBlocks();
  const models = {
    phase0: {scale: 48, rightSign: 1, densityTilt: false},
    phasePi: {scale: 48, rightSign: -1, densityTilt: false},
    noSource: {scale: 192, rightSign: 0, densityTilt: false},
    noSourceTilt: {scale: 192, rightSign: 0, densityTilt: true}
  };
  const spectra = {};
  const sectorRecords = {};
  for (const [name, model] of Object.entries(models)) {
    spectra[name] = certifyModel(blocks, model);
    sectorRecords[name] = [...spectra[name]].map(([D, s]) => ({
      D, energy_at_b0: formatInterval(s.interval), inertia: s.inertia
    }));
  }
  const endpoints = [];
  for (const b of [0n, 3n * ENERGY_DEN / 4n]) {
    const ground = {};
    const energies = {};
    for (const name of Object.keys(models)) {
      ground[name] = groundAt(spectra[name], b);
      energies[name] = {D: ground[name].D, energy: formatInterval(ground[name].interval)};
    }
    const phaseDifference = difference(ground.phasePi.interval, ground.phase0.interval);
    const densityDifference = difference(ground.noSourceTilt.interval, ground.noSource.interval);
    requireTrue(b === 0n ? phaseDifference[0] > 0n : phaseDifference[1] < 0n, "wrong phase ordering");
    requireTrue(densityDifference[0] > 0n, "density contrast lower bound not positive");
    endpoints.push({
      b: decimal(b), energies,
      E_pi_minus_E_0: formatInterval(phaseDifference),
      E_unsourced_g1_32_minus_g0: formatInterval(densityDifference),
      all_unsourced_ground_states_O_strict_lower_bound: decimal(32n * densityDifference[0])
    });
  }
  return {
    system: "Three open rungs, two projected spinful layers, 729 Fock states",
    couplings: {t: 1, J_perpendicular: 1, J_parallel: "1/3", middle_site_potential: -1,
      mu: "-1/4", sourced_h: "sqrt(2)/16", density_tilt_g: "1/32"},
    conventions: {
      charge: "D=N_layer0-N_layer1. H(b)=H(0)-bD.",
      source: "-h[(Delta_left^dagger+Delta_left) +/- (Delta_right^dagger+Delta_right)], normalized rung singlets",
      O: "n_middle-(n_left+n_right)/2. Each n is summed over both layers and spins.",
      bounds: "All two-entry energy and crossing intervals are strict rational bounds in units t=1.",
      inertia_columns: ["twice_Sz", "block_dimension", "negative_count_at_lower_bound", "negative_count_at_upper_bound"],
      density_bound: "Rayleigh variational inequality E(g) <= E(0)+g <O> for every ground state of H(0) at the specified b."
    },
    endpoints,
    imbalance_lower_envelopes: sourceBoundary(spectra.phase0, spectra.phasePi),
    sector_certificates: sectorRecords
  };
}

function printable(data) {
  return JSON.stringify(data, null, 2).replace(
    /\[\n\s*(-?\d+(?:,\s*-?\d+)*)\n\s*\]/g,
    (_, values) => "[" + values.split(",").map(value => value.trim()).join(", ") + "]"
  );
}

console.log(printable(certificate()));
