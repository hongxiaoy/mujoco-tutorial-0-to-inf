import mujoco


model = mujoco.MjModel.from_xml_path("scene.xml")
data = mujoco.MjData(model)

for _ in range(1000):
    mujoco.mj_step(model, data)

print("Timestep:", model.opt.timestep)
print("Simulation time:", data.time)