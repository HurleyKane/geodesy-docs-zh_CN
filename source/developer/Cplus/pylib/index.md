(sec-developer-Cplus-pylib)=
# Cplus.pylib

对应代码目录：`geodesy/Cplus/pylib/`

通常包含：

- `wrapper.py`：Python 侧的包装接口
- C++ 扩展的加载、输入输出检查

当 Python 版本实现性能不足时，优先把稳定的数值内核放到这里。

```{toctree}
:maxdepth: 1

wrapper.md
```