# Public Boozer Fourier benchmarks

From this directory, run the following commands with Python 3.9 or later.

```sh
python3 spectrum_benchmarks.py
python3 axis_rms_certificate.py
python3 paraboloidal_axis_bound.py
python3 elliptic_equilibrium_check.py
```

The spectrum command downloads the three files listed in the [input manifest](spectrum-inputs.json). For an offline run, give it three local file paths in manifest order. It checks both the SHA-256 and the Git blob identifier before reading the data. The manifest gives the precise upstream URLs, repository license notices, data versions and scientific references. The pinned upstream sources distribute the input files under BSD-2-Clause repository terms. The numerical output includes each computed surface and compares it with the [reference results](spectrum-results.json).

The independent calculation uses SciPy's NetCDF reader and a separate Geiger text parser. Install SciPy in the Python environment, then run `python3 independent_spectrum_check.py` with the same optional local paths. For the 75-digit rational interval quadrature alone, run `python3 independent_spectrum_check.py --axis-only`.

The elliptic-axis certificate verifies the [published RMS interval](axis-rms-interval.txt) using exact rational arithmetic. The paraboloidal-axis certificate prints the [two-point intervals](paraboloidal-axis-intervals.txt) using outward integer rounding. The elliptic return-map calculation checks selected sample trajectories numerically. The exact shear and half-range results follow from the [near-axis uniform-error proof](../proof/axis-strength-uniform-error.md).

For each flux surface, the analysis finds the direction that retains the greatest mean-square variation in magnetic field strength under uniform Boozer-angle measure. It groups harmonics by primitive integer direction in the phase \(m\theta_B-n\zeta_B\), with \(n\) measured on the full torus. It removes the constant field, and pure toroidal-variation modes enter the defect power. Each retained real cosine/sine pair contributes half its squared amplitude. These conventions extend the fixed-helicity spectral objective in [Rodríguez, Paul and Bhattacharjee](https://doi.org/10.1017/S0022377821001331).

For the radial calculation, integrate each direction's power \(W_h\) over the same sampled interval in normalized toroidal flux \(s\). Then \(W=\max_h W_h\), \(E\) includes every nonconstant mode, \(D=E-W\), and \(P=E^2-\sum_h W_h^2\), with the sum over admissible directions. The program checks both formulas and \(ED\le P\le D(2E-D)\). The tag `rms_relative` within `radial` means \(\sqrt{D/\int B_{00}^2\,ds}\). Within each surface row it instead means that surface's residual RMS divided by \(|B_{00}|\).

| Equilibrium | Surfaces and sampled \(s\) range | Common \((m,n)\) | \(E\) (T²) | \(W\) (T²) | \(D\) (T²) | \(P\) (T⁴) | Relative RMS |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| NCSX li383 | 5, 0.0104167–0.9895833 | (1,0) | 0.0128448 | 0.0122914 | 0.000553416 | 1.38227e−5 | 1.47618% |
| Landreman–Sengupta–Plunk §5.3 | 5, 0.01–0.95 | (1,0) | 0.00277072 | 0.00267446 | 0.0000962589 | 5.22069e−7 | 1.00390% |
| W7-X standard design | 97, 0.015306–0.9949 | (1,5) | 0.0334082 | 0.0166181 | 0.0167901 | 8.24566e−4 | 4.22482% |

The radial numbers are trapezoidal estimates of the stored spectra over the specified intervals. In particular, the two five-surface fixtures sample the interior sparsely. The estimate makes no prediction between measured samples beyond the quadrature model and carries no radial discretization error bar. It uses toroidal flux as the radial measure and omits the magnetic-volume Jacobian.

The NCSX fixture stores 3,478 modes per surface with \(m\le53\), \(|n|\le96\). The Landreman–Sengupta–Plunk fixture stores 2,308 per surface with \(m\le35\), \(|n|\le96\), and provides both cosine and sine coefficients. Its most external sample \(s=0.95\) has a peak breaking mode \((2,-3)\), in agreement with the edge mode reported for the aspect-ratio-ten family in [the paper's Fig. 10 and §5.3](https://doi.org/10.1017/S0022377818001344). The Geiger W7-X table stores a surface-dependent, sparse set reaching \(m=29\), \(|n|=105\) somewhere in the retained grid. Mode counts include the constant.

The W7-X source is a public design equilibrium. [Beidler et al.](https://doi.org/10.1038/s41586-021-03687-w) used measured plasma profiles and a discharge-specific equilibrium to compare neoclassical energy fluxes against a 4.5 MW power budget. The spectral calculation here quantifies different information. The energy-flux comparison would require profiles, matched equilibria, and transport calculations. [Landreman and Paul's precise QA/QH](https://doi.org/10.1103/PhysRevLett.128.035001) instead reports peak harmonic amplitudes after a 1 T field normalization. Its [original archive](https://doi.org/10.5281/zenodo.5645413) is version 2.0 under CC BY 4.0.
