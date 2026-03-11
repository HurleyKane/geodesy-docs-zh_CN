# QuadTree

对应代码文件：`geodesy/algorithm/geometry/QuadTree.py`

四叉树（QuadTree）常用于二维空间自适应划分：

- 自适应下采样/分辨率控制
- 空间索引加速（邻域查询、碰撞检测）
- 对形变场/影像的自适应网格化

如果你在 InSAR 数据降采样中需要“高梯度区域更密、平坦区域更稀”，四叉树是常见方案。
