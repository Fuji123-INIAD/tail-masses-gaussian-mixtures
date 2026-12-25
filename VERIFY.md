# Reproduction

Run the checks in a clean checkout before rebuilding the PDF. The recorded runs used CPython 3.12.3 and NumPy 2.2.6. Use a Python 3.12 virtual environment because isolated mode excludes packages installed with `pip install --user`. From the repository root in a POSIX shell, run

```sh
python3.12 -m venv ../.venv-mixtures
. ../.venv-mixtures/bin/activate
python3 -m pip install numpy==2.2.6
python3 -IB -X utf8 verify.py
```

If the dependencies are already available in the active environment, run just the last command. Keep assertions enabled. The verifier checks `SHA256SUMS`, runs `check.py` with one OpenBLAS thread and compares its output with `results.txt`, allowing for line endings. Numerical libraries and platforms can affect rounding. The checks run offline and cover finite cases only.

## Optional PDF build

Run these commands in a separate working copy. Rebuilding overwrites `paper.pdf`. The distributed PDF was built with pdfTeX 1.40.25 (TeX Live 2023, Debian). Fonts and timestamps can change its checksum.

```sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
```

## Coverage of the tests

The script enumerates sorted positive integer weights from 1 through 5, lengths 1 through 8, with implicit normalization. It checks group construction and tests the dual split on rational monotone surrogate costs, including ties. It uses exact rational elimination for gradient rows and for value differences with the last point, at dimensions 1–3 and group counts 1–4. These examples test the normalized rank argument. The analytic determinant integral, multiplicity bound, uniformity and asymptotic optimality depend on the proof.

## Single-location implementation

For a standard normal density g centered at a cell midpoint, write x for the centered observation, r for half the cell width, and h for a mean shift with |h| ≤ r. The likelihood ratio is exp(hx−h²/2). Subtract its expectation term by term. With μ_k the standard normal moments and Δ² = exp(2r²)−exp(−r²), the features are

    Z_k/g = Δ (x^k − μ_k) / sqrt(3^k k!),   k = 1,...,K.

The coefficients exp(−h²/2) h^k sqrt(3^k/k!)/Δ have total squared norm at most one by the exponential series. Use the paper's cell predictor with base and lower density both g. For z = r sqrt(2e/(K+1)), the remainder is bounded by the centered variance-two normal density times 2 sqrt(2) z^(K+1)/(1−z). Indeed maximize |x|^k exp(−x²/4), use k! ≥ (k/e)^k, and bound the subtracted expectation separately. More explicitly the uncentered term costs at most sqrt(2) z^k times that density, and |μ_k| ≤ k^(k/2) for even k by pairing, so its correction costs at most sqrt(2) z^k using k! ≥ (k/e)^k together with μ_k/k! = 1/(2^(k/2)(k/2)!). Odd corrections vanish.

Choose the smallest positive K with tail mass at most T^(−2). The normalizer adds this mass and the sum of the scaled variances of x^k to one. The update divides by the actual pre-update numerator. Joint log mixtures are evaluated with log-add-exp. At each horizon, the two maxima are taken separately over the seven baseline sequences in `check.py` (six constant and one alternating) and all M constant grid-midpoint sequences. No random training is involved. The guarantee concerns exact arithmetic. Exponentiation can overflow on extreme observations in this small demonstration.

The Gaussian evaluation test forms 62 two-dimensional finite differences from direct Gaussian evaluations at stencil points, compares with the hyperbolic-sine formula, and eliminates the same unknown score constant with one even-degree anchor. The check uses tolerance 1e−8 and includes both observation scales. It is separate from the exact rank tests.

The scalar check and the simulation use the same function to compute the projection increment. At base density one, feature 0.1 and current parameter −1, the log ratio is 0.094311 and the distance-decrease bound is 0.100833. This check directly exercises the dependence of the update on the current predictor.

## Additional test of grid rounding

For every displayed horizon the check also tests the constant sequences at all midpoints of the endpoint grid. The first such point at horizon 512 is 1/24. The loss of a nearest component there includes the full rounding penalty T/(8M²), but both nearest endpoints contribute equally. Hence the uniform mixture has regret at most log(M+1) + T/(8M²) − log 2 at a midpoint. The first midpoint gives about 2.302053 nats for the grid mixture. The maximum over the enlarged sample is still 2.564949. The sample maximum is not a bound for arbitrary sequences. No ranking between algorithms is inferred from these selected inputs. The projection predictor has different losses on these same inputs.
