import mujoco
import mujoco.viewer

# 加载仿真模型
model = mujoco.MjModel.from_xml_path("scene.xml")

# 创建仿真数据
data = mujoco.MjData(model)

# 启动被动 Viewer
with mujoco.viewer.launch_passive(model, data) as viewer:

    while viewer.is_running():

        # 推进物理仿真
        mujoco.mj_step(model, data)

        # 同步可视化状态
        viewer.sync()