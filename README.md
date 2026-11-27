
# Time-Independent Schrödinger Equation Simulation

## Overview

This project numerically solves the one-dimensional time-independent Schrödinger equation using the finite-difference method and sparse matrix eigenvalue solvers.

The simulation calculates energy eigenvalues and corresponding wavefunctions for three quantum-mechanical potential-energy models:

1. Harmonic oscillator
2. Finite square well
3. Double-well potential

The project demonstrates numerical eigenvalue computation, wavefunction normalization, orthogonality, and comparison with analytical solutions where available.

## Physical Model

The one-dimensional time-independent Schrödinger equation is

\[
-\frac{\hbar^2}{2m}\frac{d^2\psi(x)}{dx^2}
+V(x)\psi(x)=E\psi(x)
\]

where:

- \(\psi(x)\) is the wavefunction.
- \(V(x)\) is the potential energy.
- \(E\) is the energy eigenvalue.
- \(m\) is the particle mass.
- \(\hbar\) is the reduced Planck constant.

The calculations use dimensionless units with:

\[
\hbar=1,\qquad m=1
\]

## Potential-Energy Models

### 1. Harmonic Oscillator

\[
V(x)=\frac{1}{2}x^2
\]

The analytical energy eigenvalues are

\[
E_n=n+\frac{1}{2}
\]

This model provides a benchmark for validating the numerical method.

### 2. Finite Square Well

\[
V(x)=
\begin{cases}
0,& |x|\leq 2\\
10,& |x|>2
\end{cases}
\]

This model investigates bound states in a finite potential well.

### 3. Double-Well Potential

\[
V(x)=\frac{1}{2}(x^2-4)^2
\]

This symmetric potential has two minima separated by a central barrier. It provides a simple model for investigating tunneling and closely spaced energy levels.

## Numerical Method

The Hamiltonian is discretized using a second-order central finite-difference approximation for the kinetic-energy operator.

The resulting sparse Hamiltonian matrix is constructed using SciPy.

The lowest energy eigenvalues and corresponding eigenvectors are calculated using:

`scipy.sparse.linalg.eigsh`

The calculated eigenfunctions are normalized numerically, and their mutual orthogonality is evaluated.

## Simulation Parameters

| Parameter | Value |
|---|---:|
| Spatial domain | [-8, 8] |
| Spatial grid points | 1000 |
| Grid spacing | 0.016016 |
| Number of eigenstates | 4 |
| Reduced Planck constant | 1 |
| Particle mass | 1 |

## Numerical Validation

### Harmonic Oscillator

The numerical eigenvalues were compared with the analytical energy spectrum.

| State | Numerical Energy | Analytical Energy |
|---|---:|---:|
| 0 | 0.49999198 | 0.50000000 |
| 1 | 1.49995992 | 1.50000000 |
| 2 | 2.49989579 | 2.50000000 |
| 3 | 3.49979959 | 3.50000000 |

The numerical errors are consistent with the expected discretization error of the finite-difference method.

### Finite Square Well

Calculated energy eigenvalues:

| State | Numerical Energy |
|---|---:|
| 0 | 0.24882086 |
| 1 | 0.99263944 |
| 2 | 2.22264130 |
| 3 | 3.92031386 |

### Double-Well Potential

Calculated energy eigenvalues:

| State | Numerical Energy |
|---|---:|
| 0 | 1.93171910 |
| 1 | 1.93247764 |
| 2 | 5.43629202 |
| 3 | 5.49407810 |

The small splitting between the lowest two energy levels illustrates the tunneling-related structure of the symmetric double-well system.

### Wavefunction Normalization and Orthogonality

All four computed eigenfunctions were normalized to unity.

The overlap matrix was approximately the identity matrix, with off-diagonal elements on the order of \(10^{-15}\).

### Grid Refinement

A refinement test was performed by increasing the spatial grid from 1000 to 2000 points.

Halving the grid spacing reduced the harmonic oscillator energy errors by approximately a factor of four, consistent with the second-order accuracy of the central finite-difference approximation.

## Generated Figures

The simulation generates the following figures:

- `figures/energy_eigenvalues.png`
- `figures/wavefunctions.png`
- `figures/probability_densities.png`

## Installation

Clone the repository:

```bash
git clone https://github.com/SamuelONjoku/Time-Independent-Schrodinger-Equation-Simulation.git
```

Navigate into the project directory:

```bash
cd Time-Independent-Schrodinger-Equation-Simulation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Simulation

Run:

```bash
python src/time_independent_schrodinger.py
```

To select a different potential, edit the `potential_type` variable in the Python script:

```python
potential_type = "harmonic"
```

Available options:

- `"harmonic"`
- `"square_well"`
- `"double_well"`

## Project Structure

```text
Time-Independent-Schrodinger-Equation-Simulation/
│
├── figures/
│   ├── energy_eigenvalues.png
│   ├── wavefunctions.png
│   └── probability_densities.png
│
├── src/
│   └── time_independent_schrodinger.py
│
├── README.md
├── VALIDATION.md
└── requirements.txt
```

## Technologies

- Python
- NumPy
- SciPy
- Matplotlib

## Research Relevance

This project develops computational methods for studying quantum-mechanical eigenvalue problems and stationary quantum states.

The numerical framework provides a foundation for further investigations involving quantum tunneling, potential engineering, quantum dynamics, and more complex quantum systems.

## Author

**Samuel O. Njoku**

Independent Researcher in Theoretical Chemistry

GitHub: https://github.com/SamuelONjoku
ORCID: https://orcid.org/0000-0002-0149-6269
