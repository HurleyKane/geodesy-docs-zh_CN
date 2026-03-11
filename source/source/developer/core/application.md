# Application

对应代码目录：`geodesy/Application/`

该目录通常用于放置“面向任务”的组合流程（pipeline/runner），例如把：

- 数据读取（`geodesy.io`）
- 数据组织（`geodesy.frame`）
- 算法计算（`geodesy.algorithm`）
- 绘图输出（`geodesy.plotting`）

串成可复用的应用函数/类。

如果你希望文档更贴近实际工作流，建议把 `Application` 里的入口脚本在 User Guide 里做成示例。
