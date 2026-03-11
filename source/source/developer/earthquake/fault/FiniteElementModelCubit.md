# FiniteElementModelCubit

对应代码文件：`geodesy/earthquake/fault/FiniteElementModelCubit.py`

用于把断层几何组织成可供 Cubit/Trimesh 等工具生成网格的模型描述。

当你的网格生成工作流依赖 Cubit 时，该模块通常负责：

- 生成/管理 Cubit 脚本
- 组织几何实体与物理分组
- 输出求解器需要的网格文件