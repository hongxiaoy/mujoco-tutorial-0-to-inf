import mujoco


model = mujoco.MjModel.from_xml_path("scene.xml")

data = mujoco.MjData(model)

print(type(data))
print(data.time)