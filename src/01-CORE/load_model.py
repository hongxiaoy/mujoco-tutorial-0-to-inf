import mujoco


model = mujoco.MjModel.from_xml_path("scene.xml")

print(type(model))
print(model.nbody)
print(model.ngeom)
