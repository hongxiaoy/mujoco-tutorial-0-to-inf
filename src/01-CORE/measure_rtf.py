import time

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path("scene.xml")
data = mujoco.MjData(model)

with mujoco.viewer.launch_passive(model, data) as viewer:

    # 记录初始时间
    wall_start = time.perf_counter()
    sim_start = data.time

    while viewer.is_running():

        step_start = time.perf_counter()

        mujoco.mj_step(model, data)

        viewer.sync()

        elapsed = time.perf_counter() - step_start

        remaining = model.opt.timestep - elapsed

        if remaining > 0:
            time.sleep(remaining)

    # 计算经过的时间
    wall_elapsed = time.perf_counter() - wall_start
    sim_elapsed = data.time - sim_start

# 计算实时因子
rtf = sim_elapsed / wall_elapsed

print(f"Simulation time: {sim_elapsed:.3f} s")
print(f"Wall-clock time: {wall_elapsed:.3f} s")
print(f"Real-Time Factor: {rtf:.3f}")