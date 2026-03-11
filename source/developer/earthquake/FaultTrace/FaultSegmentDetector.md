# FaultSegmentDetector

对应代码文件：`geodesy/earthquake/FaultTrace/FaultSegmentDetector.py`

用于检测断层迹线的分段（segment）。

常见策略可能包括：

- 曲率/角度阈值分段
- RDP（Douglas–Peucker）简化与拐点检测
- 基于聚类或局部拟合的断裂识别