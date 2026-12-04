import time

import mujoco
import mujoco.viewer

# 加载仿真模型
model = mujoco.MjModel.from_xml_path("scene.xml")

# 创建仿真数据
data = mujoco.MjData(model)

# 启动被动 Viewer
with mujoco.viewer.launch_passive(model, data) as viewer:

    while viewer.is_running():

        # 记录当前循环的开始时间
        step_start = time.perf_counter()

        # 推进物理仿真
        mujoco.mj_step(model, data)

        # 同步可视化状态
        viewer.sync()

        # 计算本次循环的耗时
        elapsed = time.perf_counter() - step_start

        # 计算剩余等待时间
        time_until_next_step = model.opt.timestep - elapsed

        # 如果还有剩余时间，则暂停程序
        if time_until_next_step > 0:
            time.sleep(time_until_next_step)