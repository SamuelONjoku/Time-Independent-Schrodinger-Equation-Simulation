
# Numerical Validation Report

## 1. Project Overview

This project implements a numerical solution of the one-dimensional time-independent Schrödinger equation using the finite-difference method and sparse matrix eigenvalue calculations.

Three potential-energy models are investigated:

1. Harmonic oscillator
2. Finite square well
3. Double-well potential

The harmonic oscillator serves as the primary benchmark because its energy eigenvalues have known analytical solutions. The other two potentials demonstrate the solver's ability to investigate different quantum-mechanical systems.

## 2. Physical Model

The one-dimensional time-independent Schrödinger equation is:

\[
-\frac{\hbar^2}{2m}\frac{d^2\psi(x)}{dx^2}
+V(x)\psi(x)=E\psi(x)
\]

The calculations use dimensionless units:

\[
\hbar=1,\qquad m=1
\]

### 2.1 Harmonic Oscillator

\[
V(x)=\frac{1}{2}x^2
\]

### 2.2 Finite Square Well

\[
V(x)=
\begin{cases}
0,& |x|\leq 2\\
10,& |x|>2
\end{cases}
\]

### 2.3 Double-Well Potential

\[
V(x)=\frac{1}{2}(x^2-4)^2
\]

This symmetric potential has two minima at \(x=-2\) and \(x=2\), separated by a central potential barrier of height 8.

## 3. Simulation Parameters

The following parameters are used for the baseline simulations:

| Parameter | Value |
|---|---:|
| Reduced Planck constant (\hbar) | 1.0 |
| Particle mass (m) | 1.0 |
| Spatial domain | [-8, 8] |
| Number of grid points | 1000 |
| Grid spacing | 0.016016 |
| Number of eigenstates | 4 |

## 4. Numerical Method

The kinetic-energy operator is approximated using a second-order central finite-difference formula.

This produces a sparse tridiagonal Hamiltonian matrix.

The four lowest energy eigenvalues and corresponding eigenvectors are calculated using:

- NumPy
- SciPy sparse matrices
- SciPy's `eigsh` eigenvalue solver

The eigenfunctions are normalized using numerical integration.

Wavefunction orthogonality is evaluated through the numerical overlap matrix.

## 5. Harmonic Oscillator Energy Validation

The analytical harmonic oscillator energy eigenvalues are:

\[
E_n=n+\frac{1}{2}
\]

The numerical results are:

| State | Numerical Energy | Analytical Energy | Absolute Error |
|---|---:|---:|---:|
| n=0 | 0.49999198 | 0.50000000 | 8.01615297e-06 |
| n=1 | 1.49995992 | 1.50000000 | 4.00812764e-05 |
| n=2 | 2.49989579 | 2.50000000 | 1.04212811e-04 |
| n=3 | 3.49979959 | 3.50000000 | 2.00412297e-04 |

The numerical eigenvalues closely reproduce the analytical energy spectrum.

The increasing absolute error for higher states is consistent with finite spatial discretization.

## 6. Finite Square-Well Simulation

The finite square-well potential was investigated using a well width of 4 dimensionless units and an external barrier height of 10.

The calculated energy eigenvalues are:

| State | Numerical Energy |
|---|---:|
| n=0 | 0.24882086 |
| n=1 | 0.99263944 |
| n=2 | 2.22264130 |
| n=3 | 3.92031386 |

All four calculated energy levels lie below the external potential barrier.

This is consistent with bound states in the finite square-well model.

The eigenfunctions were also tested for normalization and mutual orthogonality.

## 7. Double-Well Simulation

The symmetric double-well potential was investigated using:

\[
V(x)=\frac{1}{2}(x^2-4)^2
\]

The calculated energy eigenvalues are:

| State | Numerical Energy |
|---|---:|
| n=0 | 1.93171910 |
| n=1 | 1.93247764 |
| n=2 | 5.43629202 |
| n=3 | 5.49407810 |

The energy difference between the two lowest states is:

\[
\Delta E=E_1-E_0=0.00075854
\]

The small splitting between the two lowest energy levels is consistent with tunneling-related level splitting in a symmetric double-well potential.

The numerical results demonstrate that the solver can resolve closely spaced energy eigenvalues.

## 8. Wavefunction Normalization

The normalization condition is:

\[
\int |\psi_n(x)|^2\,dx=1
\]

For all three potential models, the four calculated eigenfunctions were normalized to the displayed numerical precision:

| Potential | State 0 | State 1 | State 2 | State 3 |
|---|---:|---:|---:|---:|
| Harmonic | 1.00000000 | 1.00000000 | 1.00000000 | 1.00000000 |
| Square well | 1.00000000 | 1.00000000 | 1.00000000 | 1.00000000 |
| Double well | 1.00000000 | 1.00000000 | 1.00000000 | 1.00000000 |

All calculated eigenfunctions satisfy the normalization condition to the displayed numerical precision.

## 9. Orthogonality Validation

The orthogonality condition is:

\[
\int \psi_m^*(x)\psi_n(x)\,dx=\delta_{mn}
\]

For the harmonic oscillator benchmark, the calculated overlap matrix is:

```text
[[ 1.00000000e+00  7.77156117e-16  2.61596300e-15 -2.85882429e-15]
 [ 7.77156117e-16  1.00000000e+00 -1.05471187e-15 -1.54986701e-16]
 [ 2.61596300e-15 -1.05471187e-15  1.00000000e+00  6.66133815e-16]
 [-2.85882429e-15 -1.54986701e-16  6.66133815e-16  1.00000000e+00]]
```

The diagonal elements are unity, while the off-diagonal elements are approximately zero.

The largest absolute off-diagonal element is approximately 2.86e-15.

The square-well and double-well overlap matrices also exhibit off-diagonal elements on the order of 10^-15.

These results confirm mutual orthogonality to double-precision numerical accuracy.

## 10. Spatial Grid-Refinement Test

A spatial convergence test was performed for the harmonic oscillator by increasing the number of grid points from 1000 to 2000 while keeping the physical domain and other simulation parameters unchanged.

| Parameter | Original Grid | Refined Grid |
|---|---:|---:|
| Grid points | 1000 | 2000 |
| Grid spacing | 0.016016 | 0.008004 |

### Energy Error Comparison

| State | Error (1000 points) | Error (2000 points) |
|---|---:|---:|
| n=0 | 8.01615297e-06 | 2.00200955e-06 |
| n=1 | 4.00812764e-05 | 1.00100792e-05 |
| n=2 | 1.04212811e-04 | 2.60262997e-05 |
| n=3 | 2.00412297e-04 | 5.00507676e-05 |

### Convergence Analysis

Halving the spatial grid spacing reduces the energy eigenvalue errors by approximately a factor of four.

This behavior is consistent with the second-order spatial accuracy of the central finite-difference approximation.

The results demonstrate systematic improvement in numerical accuracy as the spatial grid is refined.

This refinement test was performed using the harmonic oscillator benchmark.

## 11. Generated Figures

The simulation generates three figures:

1. `figures/energy_eigenvalues.png`
2. `figures/wavefunctions.png`
3. `figures/probability_densities.png`

These figures illustrate the numerical energy spectrum, eigenfunctions, and probability densities for the selected potential.

## 12. Conclusion

The numerical implementation successfully solves the one-dimensional time-independent Schrödinger equation for three potential-energy models: the harmonic oscillator, finite square well, and symmetric double-well potential.

For the harmonic oscillator, the numerical eigenvalues closely reproduce the analytical energy spectrum.

The computed eigenfunctions satisfy normalization and mutual orthogonality conditions to numerical precision across all three models.

The spatial grid-refinement test supports the expected second-order convergence behavior of the finite-difference approximation for the harmonic oscillator benchmark.

The double-well calculation also resolves a closely spaced pair of low-energy eigenstates, illustrating the solver's ability to investigate tunneling-related energy splitting.

Overall, the results support the numerical consistency of the finite-difference Hamiltonian implementation and sparse eigenvalue calculation across the three investigated potential models.
