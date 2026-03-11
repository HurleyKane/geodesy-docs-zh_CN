# io

对应代码目录：`geodesy/io/`

`geodesy.io` 负责“外部数据格式 ↔ 项目内部数据结构”的适配。

常见职责：

- 读写栅格/矢量/表格等数据
- 与 PyLith/GMT 等外部工具的数据交换
- 将数据转换为 `geodesy.frame` 的对象（便于后续算法与绘图复用）

```{toctree}
:maxdepth: 2

GMTio/index.md
meshio/index.md
KMZ.md
matlib.md
pylithio.md
read_h5py.md
read_tiff_by_rasterio.md
reader_tiff.md
```
