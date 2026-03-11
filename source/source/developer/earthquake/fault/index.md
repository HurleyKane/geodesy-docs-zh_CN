(sec-developer-earthquake-fault)=
# fault

对应代码目录：`geodesy/earthquake/fault/`

该子包定义断层几何与相关计算对象，常见内容：

- 断层几何参数化（走向/倾角/滑动、长宽、中心点等）
- 断层坐标系与局部投影
- 多断层组合对象
- 与有限元网格生成（Gmsh/Cubit）对接

```{toctree}
:maxdepth: 1

RectangleFault.md
FaultGeometry.md
MultiFaultObject.md
FaultDislocation.md
FaultCoordinateSystem.md
FiniteElementModelGmsh.md
FiniteElementModelCubit.md
```
