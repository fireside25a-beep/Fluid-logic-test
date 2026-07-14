import numpy as np

# D2Q9 lattice constants
c = np.array([
    [0, 1, 0, -1, 0, 1, -1, -1, 1],
    [0, 0, 1, 0, -1, 1, 1, -1, -1]
])

w = np.array([
    4/9,
    1/9, 1/9, 1/9, 1/9,
    1/36, 1/36, 1/36, 1/36
])

tau = 0.6

# Initialize distribution function
nx, ny = 10, 10
rho0 = 1.0
u0 = np.array([0.1, 0.0])

f = np.zeros((nx, ny, 9))

for i in range(9):
    cu = 3 * (c[0, i] * u0[0] + c[1, i] * u0[1])

    f[:, :, i] = rho0 * w[i] * (
        1
        + cu
        + 0.5 * cu**2
        - 1.5 * (u0[0]**2 + u0[1]**2)
    )

# Simulation loop
for step in range(5):

    # Streaming
    for i in range(9):
        f[:, :, i] = np.roll(
            f[:, :, i],
            shift=c[:, i],
            axis=(0, 1)
        )

    # Compute macroscopic variables
    rho = np.sum(f, axis=2)
    u = np.zeros((nx, ny, 2))

    for i in range(9):
        u[:, :, 0] += c[0, i] * f[:, :, i]
        u[:, :, 1] += c[1, i] * f[:, :, i]

    u /= rho[:, :, np.newaxis]

    # BGK collision
    for i in range(9):
        cu = 3 * (
            c[0, i] * u[:, :, 0]
            + c[1, i] * u[:, :, 1]
        )

        feq = rho * w[i] * (
            1
            + cu
            + 0.5 * cu**2
            - 1.5 * (
                u[:, :, 0]**2
                + u[:, :, 1]**2
            )
        )

        f[:, :, i] = (
            f[:, :, i]
            - (1 / tau) * (f[:, :, i] - feq)
        )

# Velocity magnitude at cell (5,5)
vel = np.linalg.norm(u[5, 5])

print(vel)
