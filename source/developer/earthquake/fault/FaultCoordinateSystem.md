# FaultCoordinateSystem

对应代码文件：`geodesy/earthquake/fault/FaultCoordinateSystem.py`

断层相关计算经常需要在多个坐标系之间切换：

- 地理坐标（lon/lat）
- 投影坐标（米）
- 断层局部坐标（走向-倾向坐标系）

该模块用于集中管理这些坐标变换与约定，避免在不同脚本里重复实现。