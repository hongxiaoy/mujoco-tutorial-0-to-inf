import mujoco
import mujoco.viewer

# 加载仿真模型
model = mujoco.MjModel.from_xml_path("scene.xml")

# 创建仿真数据
data = mujoco.MjData(model)

# 启动被动 Viewer
with mujoco.viewer.launch_passive(model, data) as viewer:

    # 当 Viewer 仍在运行时，持续执行物理仿真
    while viewer.is_running():
        mujoco.mj_step(model, data)

print("Simulation finished.")