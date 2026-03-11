# Defor3DProjDataset

对应代码文件：`geodesy/frame/geodata/Defor3DProjDataset.py`

该类用于表示“投影到观测几何后的三维形变数据集”（名称中的 Proj 通常表示 projection/projection-related），
常见场景包括：

- 将 3D 形变（E/N/U 或其它分量）投影到 InSAR LOS / AZI 观测方向
- 组织多源观测（例如多条轨道）所需的几何参数
- 为后续反演（见 `Defor3DProjDatasetInversion`）提供统一数据容器

建议重点关注（结合源码）：

- 数据变量的命名约定（观测值、几何量、误差/权重等）
- 坐标系与单位（度/米、mm/ m）
- 与 `GeoDataset`/`InSARDataset` 的衔接关系