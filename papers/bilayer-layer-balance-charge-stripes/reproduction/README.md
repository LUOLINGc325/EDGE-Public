# Three-rung spectral certificate

From this directory run the following commands with Node.js. No packages or network are needed.

~~~sh
node certify-trimer.mjs > integer-check.json
cmp integer-check.json trimer-certificate.json
node verify-trimer.mjs > response-check.json
cmp response-check.json trimer-results.json
~~~

The integer program uses fraction-free elimination. The second program recomputes the finite system independently. Floating-point output can depend on engine version. Check the certified intervals if the textual comparison varies. The zero-source infinite-volume results are separate proofs.

Run `python3 check.py` and compare its JSON output with check.json for regression tests of local hop types, Fourier sign, penalty constants, contour estimate and the three positive zero-source transitions. The two scripts use different density conventions. The second script tilts half the density difference of the first. Only the first supplies the density column in the paper.
