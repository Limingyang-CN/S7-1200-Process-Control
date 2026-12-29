# Delta DOP-B10E615 · 1024 × 600

用 DOPSoft 2.00.07 打开 `WaterTank_HMI_v05_DynamicFix.dps`，配套 [变频器工程](../01_VFD_PID/)。第一页用于启停、模式切换和数值提交，第二页显示过程变量。

[宏源码](macros/) 包含 Clock 心跳和 Background 液位转换。复用时请核对 PLC 的反馈地址与数据类型。

[底图](backgrounds/) 可单独查看。在安装 Pillow 和相应字体的 Windows 环境下运行 `python build_backgrounds.py`，输出写入 generated 目录。生成的图片不含 DOPSoft 动态控件。
