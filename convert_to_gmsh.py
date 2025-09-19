import gmsh

gmsh.initialize()
gmsh.open("part.stl")

gmsh.model.mesh.generate(3)  # 3 = 3D mesh
gmsh.option.setNumber("Mesh.MshFileVersion", 1.0)
gmsh.option.setNumber("Mesh.Binary", 0)  # ASCII format
gmsh.write("part.msh")

gmsh.finalize()
