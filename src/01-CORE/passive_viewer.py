import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path("scene.xml")
data = mujoco.MjData(model)

with mujoco.viewer.launch_passive(model, data) as viewer:

    for i in range(500):
        mujoco.mj_step(model, data)

    print("Simulation time:", data.time)
    print("Ball height:", data.qpos[2])

    input("Press Enter to exit...")