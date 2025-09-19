from fipy import Grid3D, CellVariable, TransientTerm, DiffusionTerm, Viewer
import numpy as np
from stl import mesh as stl_mesh
import tqdm


def run_single_heat_transfer():
    # --- Step 1: Load STL and create approximate mesh ---
    # Load the STL file
    stl_data = stl_mesh.Mesh.from_file("part.stl")

    # Get bounds from STL
    vertices = stl_data.vectors.reshape(-1, 3)
    x_min, x_max = vertices[:, 0].min(), vertices[:, 0].max()
    y_min, y_max = vertices[:, 1].min(), vertices[:, 1].max()
    z_min, z_max = vertices[:, 2].min(), vertices[:, 2].max()

    print(
        f"STL bounds: x=[{x_min:.2f}, {x_max:.2f}], y=[{y_min:.2f}, {y_max:.2f}], z=[{z_min:.2f}, {z_max:.2f}]"
    )

    # Create a uniform grid that covers the STL bounds
    nx, ny, nz = 20, 20, 20  # mesh resolution
    dx = (x_max - x_min) / nx
    dy = (y_max - y_min) / ny
    dz = (z_max - z_min) / nz

    mesh = Grid3D(nx=nx, ny=ny, nz=nz, dx=dx, dy=dy, dz=dz)
    mesh = mesh + [[x_min], [y_min], [z_min]]

    # --- Step 2: Define material properties (example: aluminum) ---
    rho = 2700.0  # kg/m³
    cp = 900.0  # J/kgK
    k = 205.0  # W/mK
    alpha = k / (rho * cp)  # thermal diffusivity

    # --- Step 3: Define heat transfer coefficient and ambient temp ---
    h = 30.0  # W/m²K (for ~3 m/s air around small cube)
    T_inf = 300.0  # K

    # --- Step 4: Initialize temperature field ---
    temperature = CellVariable(name="T", mesh=mesh, value=320.0)

    # --- Step 5: Define PDE (diffusion inside, convection at boundaries) ---
    eq = TransientTerm(coeff=rho * cp) == DiffusionTerm(coeff=k)

    # Boundary convection (Robin condition):
    # FiPy doesn’t directly handle Robin, so we fake it by adding a surface source term.
    # Cells near boundary get extra sink term ~ h*(T - T_inf).
    x, y, z = mesh.cellCenters
    # Simple boundary mask: all boundary cells (close to min/max x,y,z)
    tol = 1e-6
    boundary_mask = (
        (np.abs(x - np.min(x)) < tol)
        | (np.abs(x - np.max(x)) < tol)
        | (np.abs(y - np.min(y)) < tol)
        | (np.abs(y - np.max(y)) < tol)
        | (np.abs(z - np.min(z)) < tol)
        | (np.abs(z - np.max(z)) < tol)
    )

    # Create source term variable
    Q = CellVariable(mesh=mesh, value=0.0)
    Q.setValue(-h * (temperature - T_inf), where=boundary_mask)

    # Modify PDE to include convection sink
    eq = TransientTerm(coeff=rho * cp) == DiffusionTerm(coeff=k) + Q

    # --- Step 6: Time stepping (3 minutes = 180 s) ---
    dt = 0.5  # s
    steps = int(180 / dt)

    for step in tqdm.trange(steps):
        eq.solve(var=temperature, dt=dt)

    # --- Step 7: Extract results ---
    core_temp = temperature((0, 0, 0))  # approximate core at cube center
    surface_temp = np.mean(temperature.value[boundary_mask])

    print(f"Final surface temperature ~ {surface_temp:.2f} K")
    print(f"Final core temperature   ~ {core_temp:.2f} K")

    # Optional: visualize
    try:
        viewer = Viewer(vars=temperature, datamin=300, datamax=320)
        viewer.plot()
    except:
        pass

    return f"Final surface temperature ~ {surface_temp:.2f} K\nFinal core temperature   ~ {core_temp:.2f} K"
