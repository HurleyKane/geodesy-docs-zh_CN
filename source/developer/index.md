# 开发者指南

## 目录约定

- `geodesy/frame`：数据框架
- `geodesy/algorithm`：算法模块
- `geodesy/io`：输入输出
- `geodesy/plotting`：绘图模块
- `geodesy/earthquake`：地震相关模块

## 文档约定

- 新增模块需补充 docstring。
- 对外 API 需在文档中可检索。
- 修改核心流程时同步更新文档。

## 构建文档

在 `lib/geodesy` 下执行：

```bash
sphinx-build -b html docs docs/_build/html
```
