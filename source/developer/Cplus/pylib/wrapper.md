# wrapper

对应代码文件：`geodesy/Cplus/pylib/wrapper.py`

该文件通常作为 Python ↔ C++ 扩展的边界层，建议关注：

- 输入数组的 dtype/shape 检查
- 坐标/单位约定（必须与 Python 层一致）
- 异常信息是否足够明确（便于定位数据问题）