# The conductivity cost of neutral coatings

Can a coating around a circular insulating hole cancel the first N angular orders with symmetric conductivity cost 2H_N − H_{2N} + o(1)? The hole radius is one, outer radius is exp(1), and all layers must be finite in number and isotropic. The cost is half the sum of the upper conductivity bound K and its reciprocal, using the allowed interval [1/K,K]. The research note proves the leading logarithm, with finite lower and upper estimates. The additive question remains unresolved.

## Reproduction

Read proof.pdf for the mathematical derivations. For the certified computations, run the following from this directory in a Python 3.12 environment.

~~~sh
python3 -m pip install python-flint==0.9.0 mpmath==1.3.0 numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
sh run.sh
~~~

Only python-flint is needed for verify.py and controls.py. The end of the script runs slower numerical cross-checks. Compare with output.txt. Final displayed digits can depend on the platform.

- verify.py reads centers.json or a path given as the first argument. It checks the upper additive estimate and exact local existence of twelve trial designs by 580-bit real-ball arithmetic. The first N−1 coordinates in each row give widths in log radius from the hole outwards. The last coordinate is K. Positive integers are encoded as decimal strings, all scaled by 10⁻⁹⁰. The widths sum to one after the final width is filled in. Each coordinate has absolute tolerance 10⁻⁴⁸. Any inconclusive inequality fails the check.
- equations.py implements the scalar flux update and its Jacobian. controls.py supplies malformed centers and perturbations. independent.py computes both fields directly using hyperbolic functions, compares selected derivatives by complex steps, and integrates the polynomial cost numerically. These diagnostics are separate from the certification.
- Optional regeneration in a scratch copy uses python3 -B generate.py followed by python3 -B verify.py. This overwrites centers.json via Newton iteration. No conclusion relies on Newton convergence.
- Regenerate coating.png with python3 -B figure.py and run pdflatex -halt-on-error proof.tex twice. The source uses newtx fonts and microtype. The figure is illustrative.

The verifier checks the stated finite boxes. It does not prove the general lower or upper theorem, trial optimality, or convergence of the observed gap. See audit.md for checks and scope, log.md and actions.jsonl for a partial development history.

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally as proposers, 50% each, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with research, derivations, checks, programming, graphics and writing.

Original text, data and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
