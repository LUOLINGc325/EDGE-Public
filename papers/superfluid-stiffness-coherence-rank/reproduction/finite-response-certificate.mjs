// Exact finite-torus check for the matched quadratic and quartic example.
// Run with Node.js or any recent JavaScript interpreter. All tests use BigInt.
const length = 16n;
const sites = 2n * length ** 2n;
const abscissae = [4n, 16n, 36n];
const weights = [175n, -56n, 9n];
for (let k = 0n; k <= 2n; ++k) {
  const moment = abscissae.reduce((sum, x, j) => sum + weights[j] * x ** k, 0n);
  if (moment !== 128n) throw new Error("The interaction moment fails to match.");
}
const aNumerator = sites * 31n ** 18n;
const aDenominator = 32n ** 18n;
const bEvenNumerator = sites * 15n ** 16n * 31n ** 2n;
const bEvenDenominator = 16n ** 16n * 32n ** 2n;
const bOddNumerator = 16384n;
const bOddDenominator = 1023n;
const check = (test) => { if (!test) throw new Error("The rational bound failed."); };
check(aNumerator > 289n * aDenominator);
check(bEvenNumerator > 171n * bEvenDenominator);
check(bOddNumerator * 1000n < 16016n * bOddDenominator);
check(aNumerator * bOddDenominator > 18n * bOddNumerator * aDenominator);
check(bEvenNumerator * bOddDenominator > 10n * bOddNumerator * bEvenDenominator);
console.log("Exact moments k=0,1,2 agree. Q1(A)>289, Q2(B)>171, Q1(B)<16.016, Q1(A)/Q1(B)>18.");
