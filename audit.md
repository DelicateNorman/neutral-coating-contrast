# Checks and limits

## Problem definition

All conductivity limits are relative to a unit background, applied only in the annulus. The insulator is represented by a Neumann condition. Separation is exact and the response coefficients vanish if and only if the normalized outer flux equals one for the physical growing modes. A single layer with K = coth(1) checks the normalization at order one. At K = 1 no order is neutral, since the bare insulating core reflects.

## General argument

- The polynomial root comparison requires the base modulus on the imaginary axis to be nondecreasing. Appending conjugate pairs successively without this restriction would leave a gap. The proof applies the comparison once to the product of all omitted factors and then splits only the logarithm. Approximate roots near the prescribed negative reals obey the needed sector condition even when multiple roots split.
- The cost identity is for finite shear products. It is applied before the limit to avoid an unsupported contour estimate for entire functions of exponential type. The proof uses local uniform convergence only near the prescribed zeros and dominated convergence for fixed-degree factors. Independent quadrature of the cost at orders 1, 8, 20 and 40 agrees with the harmonic expression to within 10⁻⁹.
- The sparse interface design interpolates with the actual rounded positions. Rounding while keeping the old coefficients generally spoils exact neutrality. Each mode's derivative includes the row factor from the reversed polynomial denominator. The derivative of the denominator contributes nothing at a zero.
- The virtual mesh is fixed before adding physical periods. At each fixed order and virtual mesh, C¹ convergence and the nonsingular derivative preserve exact cancellation in the finite laminates. The number of periods need not be uniform in order or mesh size. No uniform approximation in angular frequency is asserted. The infimum in the problem may be unattained.
- The estimated upper additive constant is below 1.21, with the expression in Section 10 checked by interval arithmetic. The harmonic lower constant is Euler's constant minus log 2. The difference between these bounds remains positive asymptotically.

## Finite checks

All trial boxes have positive layer widths and lie entirely in the admissible parameter range. The first derivative in Section 11 is with respect to the incoming flux ratio. The last-width contribution must be subtracted from every free-width derivative, and the low material contributes a factor −1/K² when differentiating with respect to K.

The contraction test uses the inverse of the exact center derivative enclosed in balls. It bounds all rows on the whole box. At N = 40 the reported trial cost exceeds the lower bound by about 0.01652543. This is an upper bound on the optimal gap. No uniqueness among other centers or other layer counts is inferred.

Seventeen invalid trials include a swapped pair of widths and ±10⁻⁴⁴ displacements of either the first width or K at N = 40. A 130-decimal-digit calculation using the full transfer matrix checks the scalar recurrence without normalization at intermediate interfaces. It also checks selected Jacobian columns at every mode by complex steps, including the first and last free widths and K. The maximum sampled derivative error at order 40 is below 10⁻¹⁰⁰. A separate calculation using both amplitudes independently reproduced the excess cost and sampled derivatives.

## Status

The question is motivated by the four primary preprints identified in Section 13. The contrast infimum over arbitrary concentric interfaces with fixed total thickness is our formulation. Earlier existence, proportional-radius uniqueness and finite laminate approximation do not by themselves determine this infimum. We did not find this precise cost question resolved in the works screened. This is a limited literature and catalog check.
