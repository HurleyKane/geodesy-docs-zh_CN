# FaultDislocation

对应代码文件：`geodesy/earthquake/fault/FaultDislocation.py`

用于描述断层位错（dislocation）相关计算：

- 根据断层几何与滑动参数，计算位移/应变等响应（具体实现可能依赖 Okada 或有限元）
- 提供与观测数据（InSAR LOS / GNSS）对接的前向模型接口

若你在反演时看到符号约定不一致（右手系/正负方向），应优先统一这里的定义。