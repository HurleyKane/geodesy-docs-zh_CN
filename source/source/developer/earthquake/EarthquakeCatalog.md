# EarthquakeCatalog

对应代码文件：`geodesy/earthquake/EarthquakeCatalog.py`

该模块通常用于管理地震事件目录（catalog），典型能力包括：

- 事件的读取/筛选/统计
- 统一事件字段（发震时刻、震级、震源机制、位置等）
- 为断层建模或形变分析提供事件输入

如果你在多个地震数据源之间切换（USGS/GCMT/本地目录），建议把差异都集中到这一层。
