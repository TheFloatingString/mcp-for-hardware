from fipy import *

# Try creating a simple uniform mesh instead of loading Gmsh
mesh = Grid3D(nx=10, ny=10, nz=10)

# Simple heat equation
T = CellVariable(mesh=mesh, value=0.0)
T.constrain(100.0, mesh.facesLeft)
T.constrain(0.0, mesh.facesRight)

eq = TransientTerm() == DiffusionTerm(coeff=1.0)

# Solve
for step in range(10):
    eq.solve(var=T, dt=0.1)

print("Heat transfer simulation completed successfully!")
print(f"Temperature range: {T.min():.2f} to {T.max():.2f}")
