# FaultGeometry

对应代码文件：`geodesy/earthquake/fault/FaultGeometry.py`

用于抽象“断层几何”本身的表达与几何运算。

常见职责：

- 断层平面/边界的几何关系计算
- 与坐标系（地理坐标/局部 ENU/投影坐标）的互转
- 为其它断层对象（如 RectangleFault）提供通用几何方法