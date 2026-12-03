import { strict as assert } from "node:assert";

const strong = [99 / 50, 1 / 50];
const aligned = [[100, 1], [1, 100]];
const crossed = [[1, 100], [100, 1]];
const temperature = 1 / 125;
const crossingEnergy = 1 / 10000;

function coefficient(weights) {
  const diagonalHigh = strong[0] * weights[0][0] / 100;
  const diagonalLow = strong[1] * weights[1][1] / 100;
  const offDiagonal = Math.sqrt(strong[0] * strong[1]) * weights[0][1] / 100;
  const eigenvalue = (diagonalHigh + diagonalLow +
    Math.hypot(diagonalHigh - diagonalLow, 2 * offDiagonal)) / 2;
  return Math.sqrt(eigenvalue);
}

// N = 2 J_line / t, with an exact common denominator d.
// I1(J_line/t)/I0(J_line/t) < N/(N+1). For nonzero segments the
// summed upper weights are 2*N*N/(2*N+1) for even lengths and
// 2*N*(N+1)/(2*N+1) for odd lengths. The upper weight for a
// crossing is its integer crossing weight / crossingDenominator.
function crossedPerronBound(weights, scaledBonds, d, crossingDenominator, testVector, ceiling) {
  const ratios = [];
  for (let line = 0; line < 2; line += 1) {
    const n = scaledBonds[line];
    for (let transverseParity = 0; transverseParity < 2; transverseParity += 1) {
      const other = 1 - transverseParity;
      const evenWeight = BigInt(weights[line][transverseParity]) * testVector[transverseParity] * n;
      const oddWeight = BigInt(weights[line][other]) * testVector[other] * (n + d);
      const numerator = 2n * n * (evenWeight + oddWeight);
      const denominator = d * (2n * n + d) * crossingDenominator * testVector[line];

      // Swapping the coordinate axes gives the other four states.
      assert.ok(ceiling[1] * numerator < ceiling[0] * denominator);
      ratios.push({ line, transverseParity, ratio: Number(numerator) / Number(denominator) });
    }
  }
  return { maximum: Math.max(...ratios.map(({ ratio }) => ratio)), ratios };
}

const alignedCoefficient = coefficient(aligned);
const crossedCoefficient = coefficient(crossed);
const chosenCoefficient = temperature / Math.sqrt(crossingEnergy);
assert.ok(crossedCoefficient < chosenCoefficient && chosenCoefficient < alignedCoefficient);
const crossedBound = crossedPerronBound(crossed, [495n, 5n], 1n, 16000n, [10n, 1n], [1n, 2n]);

// Independent check for the periodic simulation inputs. With t = 1/inverseT,
// g = t^2, and crossing weights in sixteenths, each upper crossing
// weight is the integer weight / (32*inverseT). Here J is 32/17 or 2/17.
const simulationBounds = [[8n, 593998983n], [16n, 591140864n]].map(([inverseT, ceiling]) => {
  const weights = [[1, 16], [16, 1]];
  const scaledBonds = [64n * inverseT, 4n * inverseT];
  const bound = crossedPerronBound(weights, scaledBonds, 17n,
    32n * inverseT, [4n, 1n], [ceiling, 1000000000n]);
  const t = 1 / Number(inverseT);
  return { temperature: t, crossingEnergy: t * t, ...bound };
});

console.log(JSON.stringify({
  referenceStiffnessTensor: [[1, 0], [0, 1]],
  strongBonds: strong,
  alignedCrossingWeightsInHundredths: aligned,
  crossedCrossingWeightsInHundredths: crossed,
  temperature,
  crossingEnergy,
  alignedAsymptoticCoefficient: alignedCoefficient,
  crossedAsymptoticCoefficient: crossedCoefficient,
  asymptoticTemperatureRatio: alignedCoefficient / crossedCoefficient,
  chosenCoefficient,
  crossedFiniteTemperaturePerronUpperBound: crossedBound.maximum,
  crossedFiniteTemperatureRowRatios: crossedBound.ratios,
  simulationCrossedPerronUpperBounds: simulationBounds
}, null, 2));
