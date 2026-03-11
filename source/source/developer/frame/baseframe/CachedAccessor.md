# CachedAccessor

对应代码文件：`geodesy/frame/baseframe/CachedAccessor.py`

缓存型 accessor 的实现。

目的通常是：

- 避免重复计算昂贵的派生量
- 让 `.xxx` 属性访问更高效

如果你发现同一属性多次访问都很慢，可以考虑把结果缓存到这里的机制里。