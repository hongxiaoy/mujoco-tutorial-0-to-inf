# STATE-001：认识仿真数据结构（MjData）

<!--
知识资产登记
- 知识编号：STATE-001
- 知识名称：认识仿真数据结构
- 英文名称：MjData
- 知识层级：L1 原子知识
- 所属模块：STATE 仿真状态管理
- 前置知识：CORE-002、CORE-003、CORE-005、MJCF-009
- 核心 API：mujoco.MjData()
- 核心概念：模型数据、仿真数据、状态存储、派生数据
- 示例文件：scene.xml、main.py
- 预计学习时间：5～10 分钟
- 验证状态：待本地运行验证
-->

在 MuJoCo 中，我们通过 MjModel 加载仿真模型，通过 MjData 创建仿真数据。

之前已经学习过这两个 API，但还没有系统了解 MjData 内部究竟存储了什么。

实际上，机器人运行过程中的关节位置、关节速度、控制输入、刚体位姿等信息，都可以通过 MjData 获取。

本节先认识 MjData 的整体结构，后续再分别学习其中的具体数据。

## 1. 学习目标

- 理解 MjModel 与 MjData 的区别。
- 掌握 MjData 的创建方式。
- 认识 MjData 中常见的数据字段。
- 能够查看仿真数据的基本维度。

## 2. MjModel 与 MjData

MuJoCo 使用两个核心数据结构管理仿真：

| 数据结构 | 主要职责 |
|---|---|
| MjModel | 存储仿真模型的结构与配置 |
| MjData | 存储仿真运行状态与计算结果 |

可以简单理解为：

- MjModel 描述机器人是什么样的。
- MjData 描述机器人现在是什么状态。

例如，对于一个机械臂：

**MjModel 中保存：**
- 机器人包含多少个刚体。
- 机器人包含多少个关节。
- 每个关节的类型和运动范围。
- 刚体的质量和惯性参数。
- 执行器和传感器的配置。

**MjData 中保存：**
- 当前关节位置。
- 当前关节速度。
- 当前关节加速度。
- 当前控制输入。
- 刚体当前的世界坐标位姿。
- 当前接触与动力学计算结果。

两者的关系如下：

```text
          MJCF 模型文件
                |
                v
           MjModel
          模型结构
                |
                v
            MjData
          仿真数据
                |
                v
          mj_step()
                |
                v
          更新仿真状态
```

## 3. 创建 MjData

创建 MjData 非常简单：

```python
data = mujoco.MjData(model)
```

其中，model 是已经加载的 MjModel 对象。

一个模型可以创建多个独立的 MjData 对象，用于维护不同仿真运行实例的状态。

例如：

```python
data_1 = mujoco.MjData(model)

data_2 = mujoco.MjData(model)
```

此时，两个仿真实例共享同一个模型定义，但具有各自独立的仿真状态。

这对于后续理解多环境仿真非常重要。

## 4. 认识常见的数据字段

MjData 包含大量数据字段，本节先认识最常用的几类。

| 字段 | 含义 |
|---|---|
| time | 当前仿真时间 |
| qpos | 广义位置 |
| qvel | 广义速度 |
| qacc | 广义加速度 |
| ctrl | 执行器控制输入 |
| xpos | 刚体世界位置 |
| xquat | 刚体世界朝向 |
| xmat | 刚体世界旋转矩阵 |
| geom_xpos | 几何体世界位置 |
| site_xpos | Site 世界位置 |
| contact | 接触信息 |

注意：这些字段的维度并不相同。

例如：

- qpos 的长度由模型的 nq 决定。
- qvel 的长度由模型的 nv 决定。
- xpos 的形状为 nbody × 3。
- xquat 的形状为 nbody × 4。

其中，nbody、nq 和 nv 都是 MjModel 中的模型统计量。

本节暂时不展开每个字段的具体含义，后续会逐一学习。

## 5. 查看 MjData 数据

创建 main.py：

```python
import mujoco

# 加载模型
model = mujoco.MjModel.from_xml_path(
    "scene.xml"
)

# 创建仿真数据
data = mujoco.MjData(model)

# 查看仿真时间
print("Time:", data.time)

# 查看关节状态
print("qpos:", data.qpos)
print("qvel:", data.qvel)

# 查看控制输入
print("ctrl:", data.ctrl)

# 查看刚体世界位置
print("xpos:", data.xpos)

# 查看刚体世界朝向
print("xquat:", data.xquat)
```

运行：

```bash
python main.py
```

由于刚创建的 MjData 尚未经过仿真推进，部分字段会处于初始状态。

如果需要计算当前初始状态对应的运动学和动力学派生数据，可以调用：

```python
mujoco.mj_forward(model, data)
```

## 6. 理解数据维度

我们可以通过 model 获取不同数据字段对应的维度：

```python
print("nbody:", model.nbody)
print("nq:", model.nq)
print("nv:", model.nv)
print("nu:", model.nu)

print("qpos shape:", data.qpos.shape)
print("qvel shape:", data.qvel.shape)
print("ctrl shape:", data.ctrl.shape)
print("xpos shape:", data.xpos.shape)
print("xquat shape:", data.xquat.shape)
```

其中：

| 参数 | 含义 |
|---|---|
| nbody | 刚体数量，包含 world |
| nq | 广义位置变量数量 |
| nv | 广义速度变量数量 |
| nu | 执行器数量 |

需要注意，nq 和 nv 不一定相等。例如，自由关节的位置使用 7 个变量表示，而速度使用 6 个变量表示。

因此，不能简单认为 qpos 和 qvel 一一对应。

这个问题将在 STATE-002 和 STATE-003 中进一步学习。

## 7. 一个重要注意事项：数据是动态更新的

MjData 中的许多数组直接对应 MuJoCo 底层的数据内存。

例如：

```python
position = data.qpos

mujoco.mj_step(model, data)
```

此时 position 并不是仿真推进之前的独立数据副本，它仍然引用原来的数据。

如果希望保存某一时刻的状态，应当使用 copy：

```python
position = data.qpos.copy()
```

这是一个非常重要的编程习惯。

尤其是在后续记录机器人运动轨迹、采集训练数据时，需要特别注意。

## 8. 本节总结

本节认识了 MuJoCo 的核心仿真数据结构 MjData。

最重要的代码只有：

```python
data = mujoco.MjData(model)
```

需要记住：

- MjModel 保存模型结构与配置。
- MjData 保存仿真状态与计算结果。
- qpos、qvel、qacc 分别对应位置、速度和加速度。
- xpos、xquat、xmat 用于读取刚体的世界位姿。
- 需要长期保存的数据应使用 copy()。

## 9. 掌握标准

- [ ] 能够创建 MjData。
- [ ] 理解 MjModel 与 MjData 的区别。
- [ ] 能够读取常见的 MjData 字段。
- [ ] 能够查看数据数组的维度。
- [ ] 理解数据引用与 copy() 的区别。

## 10. 参考资料

- [MuJoCo Python API](https://mujoco.readthedocs.io/en/stable/python.html)
- [MuJoCo API Types — MjData](https://mujoco.readthedocs.io/en/stable/APIreference/APItypes.html)

## 11. 后续知识

下一节将正式开始读取机器人最基础的状态信息。

下一节：STATE-002：读取关节位置（qpos）。
