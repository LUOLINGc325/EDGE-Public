// Run with node verify-slab.mjs.
const { PI, cos, sin, log, exp, sqrt, abs } = Math;

function logProduct(q) {
  let result = -q * q * log(2 * q);
  for (let h = 1; h < q; h++) {
    result += 2 * q * (q - h) * log(2 * sin(PI * h / (2 * q)));
  }
  return result;
}

function occupiedModes(q) {
  const occupied = [];
  for (let m = 0; m < 2 * q; m++) {
    for (let n = 0; n < q; n++) {
      const kx = PI * m / q;
      const ky = 2 * PI * n / q;
      const energy = -2 * (cos(kx) + cos(kx + ky));
      if (energy < 0) occupied.push({ kx, ky, energy });
    }
  }
  if (occupied.length !== q * q) throw new Error("Incorrect half filling");
  return occupied;
}

// Inversion symmetry makes the restricted one-body projector real.
function logDeterminant(q, sites, occupied) {
  const lower = sites.map(() => new Float64Array(sites.length));
  let result = 0;
  for (let i = 0; i < sites.length; i++) {
    const [x, y] = sites[i];
    for (let j = 0; j <= i; j++) {
      const [u, v] = sites[j];
      let entry = 0;
      for (const { kx, ky } of occupied) entry += cos(kx * (x - u) + ky * (y - v));
      entry /= 2 * q * q;
      for (let k = 0; k < j; k++) entry -= lower[i][k] * lower[j][k];
      if (i === j) {
        if (entry <= 0) throw new Error("Nonpositive Cholesky pivot");
        lower[i][j] = sqrt(entry);
        result += log(entry);
      } else {
        lower[i][j] = entry / lower[j][j];
      }
    }
  }
  return result;
}

const direct = [1, 3, 5, 7, 9].map(q => {
  const occupied = occupiedModes(q);
  const slab = Array.from({ length: q * q }, (_, i) => [Math.floor(i / q), i % q]);
  const directLogP = logDeterminant(q, slab, occupied);
  const productLogP = logProduct(q);
  const logError = abs(directLogP - productLogP);
  const energy = occupied.reduce((sum, mode) => sum + mode.energy, 0);
  const edgeSine = sin(PI / (2 * q));
  const expectedRatio = 1 / (q * q * edgeSine ** 4);
  const transferRatios = [0, 1].map(y => {
    const changed = slab.slice();
    changed[(q - 1) * q] = [q, y % q];
    return exp(logDeterminant(q, changed, occupied) - directLogP);
  });
  if (logError > 1e-7 || abs(energy + 4 / edgeSine ** 2) > 1e-10 ||
      transferRatios.some(ratio => abs(ratio / expectedRatio - 1) > 1e-7)) {
    throw new Error("Independent check failed at q=" + q);
  }
  return { q, directLogP, productLogP, logError, energy, transferRatios, expectedRatio };
});

const exponent = [11, 31, 101, 301, 1001, 3001].map(q => ({
  q, minusLogPOverQ3: -logProduct(q) / q ** 3,
}));
const limit = 7 * 1.2020569031595943 / (2 * PI ** 2);
console.log(JSON.stringify({ direct, exponent, limit }, null, 2));
