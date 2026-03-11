# reader_tiff

对应代码文件：`geodesy/io/reader_tiff.py`

与 GeoTIFF 相关的更通用/更高层封装（相比 `read_tiff_by_rasterio` 可能更贴近项目工作流）。

如果出现多数据源（不同卫星/产品）读取不一致的问题，建议把差异收敛到这一层。