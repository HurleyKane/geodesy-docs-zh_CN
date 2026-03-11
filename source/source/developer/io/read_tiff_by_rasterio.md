# read_tiff_by_rasterio

对应代码文件：`geodesy/io/read_tiff_by_rasterio.py`

用于使用 `rasterio` 读取 GeoTIFF 等栅格数据。

典型输出应包含：

- 栅格数组
- 仿射变换（transform）
- 坐标参考系（CRS）

这些信息后续会在 `geodesy.frame` 和绘图中用到。