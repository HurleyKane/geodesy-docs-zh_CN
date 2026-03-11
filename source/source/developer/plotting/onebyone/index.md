# plotting.onebyone

对应代码目录：`geodesy/plotting/onebyone/`

该子包倾向于“一类数据对象对应一个 accessor/绘图器”，常见结构：

- `baseframe/`：BaseDataArray/BaseDataset 的绘图 accessor
- `geodata/`：GeoDataArray/GeoDataset 的绘图 accessor
- `timeseries/`：时间序列数据的绘图接口

如果你希望在交互式分析中更顺手地调用 `.plot_*()`，通常会在这里扩展。