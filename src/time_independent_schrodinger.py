
import numpy as np
import matplotlib.pyplot as plt

from scipy.sparse import diags
from scipy.sparse.linalg import eigsh


# --------------------------------------------------
# 1. Physical and numerical parameters
# --------------------------------------------------

hbar = 1.0
mass = 1.0

x_min = -8.0
x_max = 8.0
nx = 1000

x = np.linspace(x_min, x_max, nx)
dx = x[1] - x[0]


# --------------------------------------------------
# 2. Define the potential energy function
# --------------------------------------------------

def potential(x, potential_type="harmonic"):
    """
    Define the one-dimensional potential energy.

    Available potentials:
    1. harmonic: Harmonic oscillator
    2. square_well: Finite square well
    3. double_well: Double-well potential
    """

    if potential_type == "harmonic":
        return 0.5 * x**2

    elif potential_type == "square_well":
        return np.where(np.abs(x) <= 2.0, 0.0, 10.0)

    elif potential_type == "double_well":
        return 0.5 * (x**2 - 4.0)**2

    else:
        raise ValueError(
            f"Unknown potential type: {potential_type}"
        )


potential_type = "harmonic"
V = potential(x, potential_type)


# --------------------------------------------------
# 3. Construct the finite-difference Hamiltonian
# --------------------------------------------------

# The kinetic energy operator is approximated by:
#
# -hbar^2/(2m) * d^2/dx^2
#
# using the central finite-difference formula.

kinetic_diagonal = (
    hbar**2 / (mass * dx**2)
) * np.ones(nx)

kinetic_off_diagonal = (
    -hbar**2 / (2.0 * mass * dx**2)
) * np.ones(nx - 1)

potential_diagonal = V

main_diagonal = kinetic_diagonal + potential_diagonal

H = diags(
    [
        kinetic_off_diagonal,
        main_diagonal,
        kinetic_off_diagonal
    ],
    offsets=[-1, 0, 1],
    format="csr"
)


# --------------------------------------------------
# 4. Calculate the lowest four energy eigenstates
# --------------------------------------------------

number_of_states = 4

energies, wavefunctions = eigsh(
    H,
    k=number_of_states,
    which="SA"
)

# Sort eigenvalues and corresponding eigenvectors.
indices = np.argsort(energies)

energies = energies[indices]
wavefunctions = wavefunctions[:, indices]


# --------------------------------------------------
# 5. Normalize the numerical wavefunctions
# --------------------------------------------------

for n in range(number_of_states):

    normalization = np.sqrt(
        np.trapezoid(
            np.abs(wavefunctions[:, n])**2,
            x
        )
    )

    wavefunctions[:, n] /= normalization

    # Fix arbitrary eigenvector sign for consistent plots.
    if wavefunctions[nx // 2, n] < 0 and n % 2 == 0:
        wavefunctions[:, n] *= -1



# --------------------------------------------------
# 6. Calculate analytical energies when applicable
# --------------------------------------------------

if potential_type == "harmonic":

    analytical_energies = np.array([
        hbar * (n + 0.5)
        for n in range(number_of_states)
    ])


# --------------------------------------------------
# 7. Display the energy eigenvalues
# --------------------------------------------------

print("Time-Independent Schrödinger Equation")
print("--------------------------------------")

print(f"Potential type: {potential_type}")
print(f"Spatial grid points: {nx}")
print(f"Grid spacing: {dx:.6f}")

print("\nEnergy eigenvalues:")

if potential_type == "harmonic":

    print("State    Numerical Energy    Analytical Energy    Absolute Error")

    for n in range(number_of_states):

        error = abs(
            energies[n] - analytical_energies[n]
        )

        print(
            f"{n:<9}"
            f"{energies[n]:<20.8f}"
            f"{analytical_energies[n]:<21.8f}"
            f"{error:.8e}"
        )

else:

    print("State    Numerical Energy")

    for n in range(number_of_states):

        print(
            f"{n:<9}"
            f"{energies[n]:.8f}"
        )



# --------------------------------------------------
# 8. Plot the potential and energy eigenvalues
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.plot(
    x,
    V,
    label="Harmonic oscillator potential"
)

for n in range(number_of_states):

    plt.axhline(
        energies[n],
        linestyle="--",
        label=f"Numerical E{n}"
    )

plt.xlabel("Position (x)")
plt.ylabel("Energy")
plt.title("Harmonic Oscillator Energy Eigenvalues")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "figures/energy_eigenvalues.png",
    dpi=300
)

plt.close()


# --------------------------------------------------
# 9. Plot the numerical wavefunctions
# --------------------------------------------------

plt.figure(figsize=(9, 6))

for n in range(number_of_states):

    plt.plot(
        x,
        wavefunctions[:, n],
        label=f"State n={n}"
    )

plt.xlabel("Position (x)")
plt.ylabel("Wavefunction")
plt.title("Numerical Harmonic Oscillator Wavefunctions")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "figures/wavefunctions.png",
    dpi=300
)

plt.close()


# --------------------------------------------------
# 10. Plot probability densities
# --------------------------------------------------

plt.figure(figsize=(9, 6))

for n in range(number_of_states):

    plt.plot(
        x,
        np.abs(wavefunctions[:, n])**2,
        label=f"State n={n}"
    )

plt.xlabel("Position (x)")
plt.ylabel("Probability Density")
plt.title("Harmonic Oscillator Probability Densities")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "figures/probability_densities.png",
    dpi=300
)

plt.close()



# --------------------------------------------------
# 11. Validate normalization and orthogonality
# --------------------------------------------------

print("\nWavefunction normalization:")
for n in range(number_of_states):

    norm = np.trapezoid(
        np.abs(wavefunctions[:, n])**2,
        x
    )

    print(f"State n={n}: Integral = {norm:.8f}")


print("\nWavefunction orthogonality:")

overlap_matrix = np.zeros(
    (number_of_states, number_of_states)
)

for m in range(number_of_states):
    for n in range(number_of_states):

        overlap_matrix[m, n] = np.trapezoid(
            np.conjugate(wavefunctions[:, m])
            * wavefunctions[:, n],
            x
        ).real

print(overlap_matrix)


print("\nFigures saved successfully in the figures/ directory.")
