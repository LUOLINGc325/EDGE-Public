// Run with: node verify-trimer.mjs
// The only output is JSON. No library, input file, or random seed is required.
// Energies use t=1. Site labels increase from the left contact to the right.
// Fock modes are ordered by layer, site, and spin (up before down).
const LENGTH = 3;
const SITES = 2 * LENGTH;
const UNIT = 49152;              // 3 * 2^14. All Hamiltonian entries are integer multiples of 1/UNIT.
const DEN = 1000000000000n;      // Denominator used to enclose eigenvalues by exact inertia.
const SMALL = 16384;             // s=1/SMALL, where h=sqrt(2)*s multiplies the normalized singlet.
const FINITE = 16;

function check(condition, message) {
  if (!condition) throw new Error(message);
}

function popcount(bits) {
  let count = 0;
  while (bits) {
    bits &= bits - 1;
    count++;
  }
  return count;
}

function occupation(bits, site) {
  return (bits >>> (2 * site)) & 3; // 0, 1, 2 denote empty, up, down.
}

function particleCounts(bits) {
  const layerMask = (1 << (2 * LENGTH)) - 1;
  return [popcount(bits & layerMask), popcount(bits >>> (2 * LENGTH))];
}

function makeBasis(difference) {
  const basis = [];
  for (let word = 0; word < 3 ** SITES; word++) {
    let digits = word, bits = 0, twiceSpinZ = 0;
    for (let site = 0; site < SITES; site++) {
      const digit = digits % 3;
      digits = Math.floor(digits / 3);
      bits |= digit << (2 * site);
      twiceSpinZ += (digit === 1) - (digit === 2);
    }
    const [n1, n2] = particleCounts(bits);
    // A scalar Hamiltonian has every spin multiplet represented at this S_z.
    if (n1 - n2 === difference && twiceSpinZ === Math.abs(difference) % 2) basis.push(bits);
  }
  return basis;
}

// Algebra of projected fermions in the physical Fock order, applied rightmost first.
function act(bits, mode, create) {
  const bit = 1 << mode;
  if (create ? occupation(bits, mode >> 1) !== 0 : !(bits & bit)) return null;
  return { bits: bits ^ bit, sign: popcount(bits & (bit - 1)) % 2 ? -1 : 1 };
}

function product(bits, operations) {
  let sign = 1;
  for (const [mode, create] of operations) {
    const next = act(bits, mode, create);
    if (!next) return null;
    bits = next.bits;
    sign *= next.sign;
  }
  return { bits, sign };
}

// Coefficients of sqrt(2)*Delta_i^dagger. Each orientation has magnitude one.
function pairCreation(bits, rung) {
  const transitions = [];
  for (let spin = 0; spin < 2; spin++) {
    const first = 2 * rung + spin;
    const second = 2 * (LENGTH + rung) + 1 - spin;
    const state = product(bits, [[second, true], [first, true]]);
    if (!state) continue;
    const crossings = popcount(bits & ((1 << first) - 1)) + popcount(bits & ((1 << second) - 1));
    check(state.sign === (crossings % 2 ? -1 : 1), 'singlet fermion sign');
    transitions.push({ bits: state.bits, sign: (spin ? -1 : 1) * state.sign });
  }
  return transitions;
}

const bonds = [];
for (let layer = 0; layer < 2; layer++) {
  for (let i = 0; i + 1 < LENGTH; i++) {
    bonds.push({ a: layer * LENGTH + i, b: layer * LENGTH + i + 1, hop: UNIT, halfExchange: UNIT / 6 });
  }
}
for (let i = 0; i < LENGTH; i++) bonds.push({ a: i, b: i + LENGTH, hop: 0, halfExchange: UNIT / 2 });

function build(basis, phase, sUnits) {
  const index = new Map(basis.map((bits, i) => [bits, i]));
  const matrix = basis.map(() => new Int32Array(basis.length));
  for (const [column, bits] of basis.entries()) {
    for (let site = 0; site < SITES; site++) {
      if (occupation(bits, site)) {
        // Central electron potential -1. Grand potential uses mu=-1/4.
        matrix[column][column] += site % LENGTH === 1 ? -3 * UNIT / 4 : UNIT / 4;
      }
    }
    for (const { a, b, hop, halfExchange } of bonds) {
      const sa = occupation(bits, a), sb = occupation(bits, b);
      if (sa && sb && sa !== sb) {
        matrix[column][column] -= halfExchange;
        const ma = 2 * a + sa - 1, mb = 2 * b + sb - 1;
        const flipped = product(bits, [[mb, false], [mb ^ 1, true], [ma, false], [ma ^ 1, true]]);
        check(flipped && flipped.sign === 1, 'exchange fermion sign');
        matrix[index.get(flipped.bits)][column] += halfExchange * flipped.sign;
      }
      if (hop && Boolean(sa) !== Boolean(sb)) {
        const from = sa ? a : b, to = sa ? b : a, spin = (sa || sb) - 1;
        const moved = product(bits, [[2 * from + spin, false], [2 * to + spin, true]]);
        matrix[index.get(moved.bits)][column] -= hop * moved.sign;
      }
    }
    if (sUnits) {
      for (const [rung, orientation] of [[0, 1], [LENGTH - 1, phase]]) {
        for (const created of pairCreation(bits, rung)) {
          const row = index.get(created.bits), amplitude = -sUnits * orientation * created.sign;
          const ns = particleCounts(bits), ms = particleCounts(created.bits);
          check(ms[0] === ns[0] + 1 && ms[1] === ns[1] + 1, 'source layer charges');
          matrix[row][column] += amplitude;
          matrix[column][row] += amplitude;
        }
      }
    }
  }
  for (let i = 0; i < matrix.length; i++) {
    for (let j = 0; j < i; j++) check(matrix[i][j] === matrix[j][i], 'Hermiticity');
  }
  return matrix;
}

function swapped(bits) {
  const mask = (1 << (2 * LENGTH)) - 1;
  const [n1, n2] = particleCounts(bits);
  return { bits: ((bits & mask) << (2 * LENGTH)) | (bits >>> (2 * LENGTH)), sign: (n1 * n2) % 2 ? -1 : 1 };
}

function checkMirror(basis, matrix, otherBasis, otherMatrix) {
  const index = new Map(otherBasis.map((bits, k) => [bits, k]));
  const mirror = basis.map(swapped);
  for (let i = 0; i < basis.length; i++) {
    for (let j = 0; j < basis.length; j++) {
      const mi = mirror[i], mj = mirror[j];
      check(otherMatrix[index.get(mi.bits)][index.get(mj.bits)] === mi.sign * mj.sign * matrix[i][j],
        'layer reflection including Fock-order permutation');
    }
  }
}

// Symmetric Jacobi diagonalization supplies approximate eigenvectors for the spectral sums.
// Exact sign certificates below use only integer Hamiltonians and do not use these vectors.
let maxEigenResidual = 0, maxOrthogonalityError = 0;
function diagonalize(integerMatrix) {
  const n = integerMatrix.length;
  const matrix = integerMatrix.map(row => Float64Array.from(row, v => v / UNIT));
  const rotations = matrix.map((_, i) => Float64Array.from({ length: n }, (_, j) => Number(i === j)));
  let converged = false;
  for (let sweep = 0; sweep < 80; sweep++) {
    let largest = 0;
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) {
      const off = matrix[p][q];
      largest = Math.max(largest, Math.abs(off));
      if (Math.abs(off) < 2e-15) continue;
      const ratio = (matrix[q][q] - matrix[p][p]) / (2 * off);
      const tangent = (ratio >= 0 ? 1 : -1) / (Math.abs(ratio) + Math.hypot(1, ratio));
      const c = 1 / Math.hypot(1, tangent), s = tangent * c;
      matrix[p][p] -= tangent * off;
      matrix[q][q] += tangent * off;
      matrix[p][q] = matrix[q][p] = 0;
      for (let r = 0; r < n; r++) {
        if (r !== p && r !== q) {
          const x = matrix[r][p], y = matrix[r][q];
          matrix[r][p] = matrix[p][r] = c * x - s * y;
          matrix[r][q] = matrix[q][r] = s * x + c * y;
        }
        const x = rotations[r][p], y = rotations[r][q];
        rotations[r][p] = c * x - s * y;
        rotations[r][q] = s * x + c * y;
      }
    }
    if (largest < 2e-13) { converged = true; break; }
  }
  check(converged, 'Jacobi sweep limit');
  const order = Array.from({ length: n }, (_, i) => i).sort((i, j) => matrix[i][i] - matrix[j][j]);
  const values = order.map(i => matrix[i][i]);
  const vectors = order.map(i => Float64Array.from(rotations, row => row[i]));
  for (let i = 0; i < n; i++) {
    const v = vectors[i];
    let squared = 0;
    for (let r = 0; r < n; r++) {
      let x = -values[i] * v[r];
      for (let k = 0; k < n; k++) x += integerMatrix[r][k] * v[k] / UNIT;
      squared += x * x;
    }
    maxEigenResidual = Math.max(maxEigenResidual, Math.sqrt(squared));
    for (let j = 0; j <= i; j++) {
      maxOrthogonalityError = Math.max(maxOrthogonalityError, Math.abs(dot(v, vectors[j]) - Number(i === j)));
    }
  }
  return { values, vectors };
}

function dot(a, b) {
  let result = 0;
  for (let i = 0; i < a.length; i++) result += a[i] * b[i];
  return result;
}

function density(basis, amplitudes) {
  const layers = [[0, 0, 0], [0, 0, 0]];
  for (const [index, bits] of basis.entries()) {
    const probability = amplitudes[index] ** 2;
    for (let site = 0; site < SITES; site++) {
      if (occupation(bits, site)) layers[Math.floor(site / LENGTH)][site % LENGTH] += probability;
    }
  }
  const average = layers[0].map((value, j) => (value + layers[1][j]) / 2);
  return { layers, average, layerParticleNumbers: layers.map(row => row.reduce((a, b) => a + b, 0)),
    centerMinusEndAverage: average[1] - (average[0] + average[2]) / 2 };
}

function addDensityProbe(matrix, basis, gUnits) {
  // O=average over layers of [n_C-(n_L+n_R)/2].
  for (const [j, bits] of basis.entries()) {
    for (let site = 0; site < SITES; site++) {
      if (occupation(bits, site)) matrix[j][j] += (site % LENGTH === 1 ? gUnits / 2 : -gUnits / 4);
    }
  }
}

function chargeBlocks(basis, matrix) {
  const indices = new Map();
  for (const [i, bits] of basis.entries()) {
    const [n1] = particleCounts(bits);
    if (!indices.has(n1)) indices.set(n1, []);
    indices.get(n1).push(i);
  }
  const blocks = new Map();
  for (const [n1, rows] of indices) {
    const masks = rows.map(r => basis[r]);
    const submatrix = rows.map(i => Int32Array.from(rows, j => matrix[i][j]));
    blocks.set(n1, { basis: masks, ...diagonalize(submatrix) });
  }
  return blocks;
}

function pairVector(initial, final, rung, create) {
  const out = new Float64Array(final.basis.length);
  const index = new Map(final.basis.map((bits, i) => [bits, i]));
  for (const [k, bits] of initial.basis.entries()) {
    for (let spin = 0; spin < 2; spin++) {
      const a = 2 * rung + spin, b = 2 * (LENGTH + rung) + 1 - spin;
      const moves = create ? [[b, true], [a, true]] : [[a, false], [b, false]];
      const moved = product(bits, moves);
      if (moved) out[index.get(moved.bits)] += initial.vectors[0][k] * (spin ? -1 : 1) * moved.sign / Math.SQRT2;
    }
  }
  return out;
}

function staticResponse(basis, matrix) {
  const blocks = chargeBlocks(basis, matrix);
  const initial = Array.from(blocks.values()).sort((a, b) => a.values[0] - b.values[0])[0];
  const [n1, n2] = particleCounts(initial.basis[0]);
  const result = { particles: [n1, n2], totalParticles: n1 + n2, energy: initial.values[0],
    density: density(initial.basis, initial.vectors[0]), equalTime: 0, removal: 0, addition: 0 };
  for (const create of [false, true]) {
    const final = blocks.get(n1 + (create ? 1 : -1));
    if (!final) continue;
    const left = pairVector(initial, final, 0, create);
    const right = pairVector(initial, final, LENGTH - 1, create);
    if (!create) result.equalTime = dot(left, right);
    let response = 0;
    for (const [m, energy] of final.values.entries()) {
      const denominator = energy - initial.values[0];
      check(denominator > 0, 'charge-transfer spectral gap');
      response += 2 * dot(left, final.vectors[m]) * dot(right, final.vectors[m]) / denominator;
    }
    result[create ? 'addition' : 'removal'] = response;
  }
  result.chi = result.removal + result.addition;
  return result;
}

// Bareiss elimination gives the leading principal determinants. Their sign changes
// equal the number of eigenvalues below q/DEN (Sylvester inertia and unpivoted LDL).
// A zero pivot or an inexact division stops the verification.
function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}

function inertiaBelow(matrix, q) {
  const offset = q * BigInt(UNIT), common = gcd(DEN, offset);
  const scale = DEN / common, shift = offset / common;
  const work = matrix.map((row, i) => Array.from(row, (v, j) => BigInt(v) * scale - (i === j ? shift : 0n)));
  let previous = 1n, negatives = 0;
  for (let k = 0; k < work.length; k++) {
    const pivot = work[k][k];
    check(pivot !== 0n, 'zero leading minor at position ' + k);
    if ((pivot > 0n) !== (previous > 0n)) negatives++;
    for (let i = k + 1; i < work.length; i++) {
      for (let j = i; j < work.length; j++) {
        const numerator = pivot * work[i][j] - work[i][k] * work[k][j];
        const quotient = numerator / previous;
        check(quotient * previous === numerator, 'nonintegral Bareiss division');
        work[i][j] = work[j][i] = quotient;
      }
    }
    previous = pivot;
  }
  return negatives;
}

function groundBracket(matrix, estimate) {
  const center = BigInt(Math.round(estimate * Number(DEN) / 8)) * 8n;
  const lo = center - 8n, hi = center + 8n;
  check(inertiaBelow(matrix, lo) === 0 && inertiaBelow(matrix, hi) === 1, 'ground energy enclosure');
  return { lo, hi };
}

function difference(a, b) {
  return { lo: a.lo - b.hi, hi: a.hi - b.lo };
}

function sectorSpectrum(d, phase, sUnits, gUnits) {
  const basis = makeBasis(d), matrix = build(basis, phase, sUnits);
  if (gUnits) addDensityProbe(matrix, basis, gUnits);
  const opposite = makeBasis(-d), reflected = build(opposite, phase, sUnits);
  if (gUnits) addDensityProbe(reflected, opposite, gUnits);
  checkMirror(basis, matrix, opposite, reflected);
  const { values, vectors } = diagonalize(matrix);
  return { basis, matrix, values, ground: vectors[0], bracket: groundBracket(matrix, values[0]) };
}

function profile(phase, sUnits, gUnits = 0) {
  return [0, 1, 2, 3].map(d => sectorSpectrum(d, phase, sUnits, gUnits));
}

function globalGround(sectors, bQuarters) {
  const rows = [];
  for (let d = -3; d <= 3; d++) {
    const block = sectors[Math.abs(d)], shift = BigInt(bQuarters * d) * DEN / 4n;
    rows.push({ d, energy: block.values[0] - bQuarters * d / 4,
      ticks: { lo: block.bracket.lo - shift, hi: block.bracket.hi - shift } });
  }
  const ordered = [...rows].sort((a, b) => a.energy - b.energy);
  const winner = ordered[0], own = sectors[Math.abs(winner.d)];
  const internalGap = own.values[1] - own.values[0];
  const gap = Math.min(internalGap, ordered[1].energy - winner.energy);
  const gapMilli = Math.floor(1000 * gap) - 1;
  check(gapMilli > 0, 'global ground multiplet must be isolated at the test bias');
  const gapTicks = BigInt(gapMilli) * DEN / 1000n;
  check(inertiaBelow(own.matrix, own.bracket.hi + gapTicks) === 1, 'next multiplet in winning sector');
  for (const row of ordered.slice(1)) check(row.ticks.lo > winner.ticks.hi + gapTicks, 'competing layer charge');
  check(winner.d >= 0, 'expected sign of ground layer difference for these fields');
  return { b: bQuarters / 4, D: winner.d, energy: winner.energy, ticks: winner.ticks,
    distinctMultipletGap: gap, certifiedGapLowerBound: gapMilli / 1000,
    sectorEnergiesByD: rows.map(row => row.energy), density: density(own.basis, own.ground) };
}

const zero = profile(1, 0);
const same = profile(1, UNIT / FINITE);
const opposite = profile(-1, UNIT / FINITE);
const pushed = profile(1, 0, UNIT / 32);
const responses = [0, 1].map(d => staticResponse(zero[d].basis, zero[d].matrix));
for (const d of [0, 1]) {
  check(Math.abs(responses[d].energy - zero[d].values[0]) < 1e-10, 'charge-resolved ground sector');
}

// For s=h/sqrt(2), E_opposite(s)-E_same(s)=4*s^2*chi+O(s^4).
// A number rotation taking each pair to its negative makes each energy even in s.
// In a fixed minimal-S_z block the ground level is isolated by more than 1/10.
// For |s| <= r=1/125 the perturbation has norm <= 3*r: each normalized local
// (Delta+Delta^dagger) has norm 1. The normal unperturbed matrix confines its
// perturbed spectrum to these disks. The isolated eigenvalue is analytic there.
// Cauchy's coefficient bound and geometric summation give the absolute remainder
// for the difference as <= (6/125)*(125/SMALL)^4/(1-(125/SMALL)^2).
function certifyResponse(d) {
  check(inertiaBelow(zero[d].matrix, zero[d].bracket.hi + DEN / 10n) === 1, 'analyticity gap');
  const plus = sectorSpectrum(d, 1, UNIT / SMALL, 0), minus = sectorSpectrum(d, -1, UNIT / SMALL, 0);
  const delta = difference(minus.bracket, plus.bracket);
  const size = BigInt(SMALL), rInverse = 125n;
  const numerator = 6n * rInverse ** 3n * DEN;
  const denominator = size ** 2n * (size ** 2n - rInverse ** 2n);
  const errorTicks = (numerator + denominator - 1n) / denominator;
  const chiLo = (delta.lo - errorTicks) * size ** 2n;
  const chiHi = (delta.hi + errorTicks) * size ** 2n;
  const chiDen = 4n * DEN;
  check(d === 0 ? chiLo > 0n : chiHi < 0n, 'sign of zero-source static susceptibility');
  check(responses[d].chi > Number(chiLo) / Number(chiDen) && responses[d].chi < Number(chiHi) / Number(chiDen),
    'Lehmann result in independent rational enclosure');
  return { D: d, smallSourceCoefficient: '1/' + SMALL, sameTicks: plus.bracket, oppositeTicks: minus.bracket,
    energyDifferenceTicks: delta, analyticRemainderCeilingTicks: errorTicks,
    chiLoNumerator: chiLo, chiHiNumerator: chiHi, chiDenominator: chiDen,
    approximateChiBounds: [Number(chiLo) / Number(chiDen), Number(chiHi) / Number(chiDen)] };
}

const susceptibilityCertificates = [0, 1].map(certifyResponse);
const observations = [0, 3].map(b => {
  const noSource = globalGround(zero, b), inPhase = globalGround(same, b);
  const antiphase = globalGround(opposite, b), gSource = globalGround(pushed, b);
  const delta = difference(antiphase.ticks, inPhase.ticks);
  const densityRise = difference(gSource.ticks, noSource.ticks);
  check(b === 0 ? delta.lo > 0n : delta.hi < 0n, 'finite-source energy ordering');
  check(densityRise.lo > 0n, 'center-minus-ends witness');
  return { b: b / 4, noSource, inPhase, antiphase, densityProbe: gSource,
    finiteSourceDifference: antiphase.energy - inPhase.energy, finiteSourceDifferenceTicks: delta,
    densityEnergyRiseTicks: densityRise, isolatedCellDensitySlope: (gSource.energy - noSource.energy) * 32 };
});

const crossings = [0, 1, 2].map(d => ({
  fromD: d, toD: d + 1, bias: zero[d + 1].values[0] - zero[d].values[0],
  ticks: difference(zero[d + 1].bracket, zero[d].bracket)
}));
for (let i = 1; i < crossings.length; i++)
  check(crossings[i - 1].ticks.hi < crossings[i].ticks.lo, 'zero-source charge-sector envelope');

// One horizontal rung-to-rung link has two layer bonds. One vertical cell link
// has six. Each projected two-site hopping operator with coefficient tau has
// norm |tau|. Hence the perturbation norm per cell is at most 8|tau|.
// The elementary bounds E_0 - T*ln(729) <= F <= E_0 add T*ln(729)
// to each difference enclosure. ln(729)<7. The concavity of F(g) gives
// <O> >= [F(g)-F(0)]/g at g=0, also for any zero-temperature minimizing state.
const commonDen = 131072n;
const simultaneousErrorNumerator = 39n; // 16/65536 + 7/131072.
const arrayBounds = observations.map(record => {
  const delta = record.finiteSourceDifferenceTicks, rise = record.densityEnergyRiseTicks;
  const combinedDen = commonDen * DEN;
  const lo = delta.lo * commonDen - simultaneousErrorNumerator * DEN;
  const hi = delta.hi * commonDen + simultaneousErrorNumerator * DEN;
  const densityLo = 32n * (rise.lo * commonDen - simultaneousErrorNumerator * DEN);
  check(record.b === 0 ? lo > 0n : hi < 0n, 'phase comparison on connected array');
  check(densityLo > 0n, 'density modulation on connected array');
  return { b: record.b, denominator: combinedDen, finiteSourceLoNumerator: lo, finiteSourceHiNumerator: hi,
    zeroSourceDensityLoNumerator: densityLo,
    approximateFiniteSourceBounds: [Number(lo) / Number(combinedDen), Number(hi) / Number(combinedDen)],
    approximateDensityLowerBound: Number(densityLo) / Number(combinedDen) };
});
check(maxEigenResidual < 1e-10 && maxOrthogonalityError < 1e-10, 'spectral residual tolerance');

const result = {
  convention: {
    Hamiltonian: 'Projected spin-1/2 bilayer, three open rungs, t=1 within each leg, t_perp=0, J_leg=1/3, J_rung=1. Each exchange is J*(S_i.S_j-n_i*n_j/4).',
    potentials: 'Electron potentials [0,-1,0] in each layer, common mu=-1/4. Bias contributes -b*(N1-N2).',
    pair: 'Delta_i^dagger=(c_1i,up^dagger c_2i,down^dagger-c_1i,down^dagger c_2i,up^dagger)/sqrt(2). X_i=Delta_i+Delta_i^dagger.',
    sources: 'H_source=-h_L X_L-h_R X_R. Same/oppose use (h,h)/(h,-h), h=sqrt(2)/16. Spectral chi=-d_L d_R E at zero source and equalTime=<Delta_L^dagger Delta_R>.',
    density: 'O=(n_1C+n_2C)/2-(n_1L+n_2L+n_1R+n_2R)/4. The density probe adds +(1/32)*O at h=0.',
    ensemble: 'Grand energy at specified b and common mu. Pair probes conserve D=N1-N2 and change total N by two. At zero source the two selected biases have total N equal to 4 and 3.',
    basis: 'All 3^6 projected configurations. For each D one minimal |S_z| representative of every SU(2) multiplet. Signed layer swap separately checked for all reported Hamiltonians.',
    energyTicksDenominator: DEN, sectorColumnsD: [-3,-2,-1,0,1,2,3],
    minimalSpinDimensionsByAbsD: zero.map(block => block.basis.length)
  },
  approximateLehmannResponse: responses,
  zeroSourceBiasCrossings: crossings,
  globalGroundsAndDensities: observations,
  independentSusceptibilitySignCertificates: susceptibilityCertificates,
  spectrumCertificates: {
    integerMatrixEnergyDenominator: UNIT,
    method: 'Bareiss leading-minor inertia. Every reported ground-energy interval has counts 0,1 at its integer endpoints. Global gap lower bounds also check the next multiplet in the winning D sector and every competing D.',
    spectralResidualMax: maxEigenResidual, orthogonalityErrorMax: maxOrthogonalityError
  },
  connectedArray: {
    cell: 'Repeat the three-rung cells along x and y with even horizontal period. Add real intralayer nearest-neighbor hopping tau on each of the eight intercell bonds per cell.',
    phases: 'In the alternating test L_n=(-1)^n h and R_n=(-1)^(n+1) h. Adjacent edge rungs R_n and L_(n+1) have the same stripe phase. A sign reversal of both contacts in an isolated cell is a global charge rotation.',
    simultaneousRange: '0 < tau <= 1/65536, 0 <= T <= 1/131072; the zero-source density and finite-source phase bounds apply uniformly in volume.',
    estimates: arrayBounds,
    scope: 'Ranks the equilibrium energy/free-energy response to the specified finite pair probes. The static susceptibility signs certified above concern one cell. Spontaneous two-dimensional superconductivity, a zero-source two-dimensional phase sign, and fixed-total-density causality require separate evidence.'
  }
};
console.log(JSON.stringify(result, (_, value) => {
  if (typeof value === 'bigint') return value.toString();
  if (typeof value === 'number' && !Number.isInteger(value)) return Number(value.toPrecision(11));
  return value;
}, 2));
