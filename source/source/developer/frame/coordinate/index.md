(sec-developer-frame-coordinate)=
# coordinate

对应代码目录：`geodesy/frame/coordinate/`

该子包用于定义坐标系与坐标变换：

- 地理坐标（经纬度）
- 投影坐标（米）
- 局部坐标（ENU 等）

在断层建模、InSAR/GNSS 数据融合时，坐标约定必须统一，建议把核心变换集中在这里。

```{toctree}
:maxdepth: 1

BaseCoordinateSystem.md
CoordinateSystem.md
CoordinateAffineTransform.md
coordinate_transform.md
```
