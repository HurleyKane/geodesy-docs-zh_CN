# Defor3DProjDatasetInversion

对应代码文件：`geodesy/frame/geodata/Defor3DProjDatasetInversion.py`

## overview
该模块用于对形变投影数据进行反演，常见功能包括：

1. 窗口化/子区域裁剪（windowing），便于在局部范围内求解
2. 选择同质/代表性点位（homogeneous points），用于降采样或稳健估计
3. 基于多视角投影观测反演三维形变分量（与 Defor3DProjDataset 配合）


## function

### class: `Defor3DInversion`
`def load_dataset(cls, filename_or_obj: str, **kwargs) -> Defor3DInversion` : load the deformation data
