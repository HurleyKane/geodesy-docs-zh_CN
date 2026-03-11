# RectangleFault

对应代码文件：`geodesy/earthquake/fault/RectangleFault.py`

矩形断层模型是最常见的参数化断层表示之一，通常包含：

- 几何：位置、走向、倾角、长度、宽度、埋深
- 运动学：滑动量（strike-slip / dip-slip / tensile）
- 派生量：断层角点坐标、投影到地表的迹线等

在 InSAR/GNSS 反演里，矩形断层常作为基础单元进行线性/非线性求解。