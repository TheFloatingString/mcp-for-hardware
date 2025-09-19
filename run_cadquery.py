import cadquery as cq
from cadquery import exporters

part = cq.Workplane("XY").box(20.0, 20.0, 5.0)
part = part.faces(">Z").workplane().hole(3)
exporters.export(part, "part.stl")
