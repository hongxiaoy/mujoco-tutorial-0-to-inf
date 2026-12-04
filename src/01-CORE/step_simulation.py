import mujoco


model = mujoco.MjModel.from_xml_path("scene.xml")
data = mujoco.MjData(model)

print("Before step:")
print("Time:", data.time)
print("Height:", data.qpos[2])
print("Velocity:", data.qvel[2])

mujoco.mj_step(model, data)

print("After step:")
print("Time:", data.time)
print("Height:", data.qpos[2])
print("Velocity:", data.qvel[2])
