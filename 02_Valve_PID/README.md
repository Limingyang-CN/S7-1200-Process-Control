# 02 调节阀单回路 Valve（watertank_Value）

## 打开方式

- 软件：**TIA Portal V16 工程格式**（S7-1200）
- 打开：`watertank_Value\test.ap16`
- 最后保存：2026-12-29 14:35
- 必须保留 `watertank_Value` 整个文件夹（`test.ap16` + `System\`、`XRef\`、`IM\`、`Vci\` 等）。

## 工程内容

- 调节阀单回路 PID：`PID_调节阀`。
- 含调节阀手/自动切换、`调节阀PID输出`、`调节阀输出原始值/归一化值`、`模拟量输出暂存`、`TON_调节阀模式超时` 等逻辑。
- 含 `调节阀Trace` 采样配置（配合 TIA Trace 记录曲线），使用 OB1 与 OB30 循环中断。

[打开数据目录](../data/02_Valve_PID/)

## 资料（实测数据与表格）

| 文件 | 说明 |
|---|---|
| `调节阀Trace.csv` | 早期调节阀开度调试记录（桌面采集） |
| `调节阀Trace_1.csv` ～ `调节阀Trace_7.csv` | 2026-12-28 ～ 12-29 的 TIA Trace 记录导出（阶跃/整定过程） |
| `调节阀Trace_1.ttrecx` | TIA Trace 记录配置文件 |
| `PID整定4比1衰减实验数据表.xlsx` | 4:1 衰减整定法实验数据表 |

## 说明

- Trace 文件为 TIA Portal 导出/记录数据，`.ttrecx` 需在同版本 TIA Trace 中载入使用。
- 上机前请核对模拟量输出通道与调节阀接线。
