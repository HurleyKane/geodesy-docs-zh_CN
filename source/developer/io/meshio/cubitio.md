# cubitio

对应代码目录：`geodesy/io/meshio/cubitio/`

主要内容：

- `cubitio.py`：Cubit 交互/脚本生成封装
- `generate_mesh.py`：网格生成流程
- `earthquake.py`：断层/地震相关的网格辅助

如果你的目标是“从断层几何生成可计算的有限元网格”，这一块通常会与 `geodesy.earthquake.fault` 联动。