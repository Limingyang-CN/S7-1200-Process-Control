# 05 SCADA 中控监控（中控 InPlant SCADA V7.8 · PROJECT01）

## 打开方式

- 软件：**中控 InPlant SCADA V7.8**（单机/操作站 OA0）
- 打开：`PROJECT01\Project.scp`
- 最后保存：2026-12-14 19:18
- `PROJECT01` 整个文件夹即工程，必须整体拷贝/移动。

## 目录说明

| 路径 | 内容 |
|---|---|
| `Project.scp` / `Project.xml` / `ProjectVersion.ini` / `ProductVersion.ini` | 工程入口与版本信息 |
| `TagList\TagList.dat` | 实时数据库标签表 |
| `HMI\OA0\PIC\` | 画面文件：`首页页面.pic`、`登录页面.pic`、`单机监控页面.pic`（及 `.vbs` 脚本） |
| `HMI\OA0\SDB\vxdatabase.db`、`SDB\DriversCfg\...\RuntimeConfig.xml` | 变量库、设备驱动配置 |
| `HMI\OA0\THUMBNAIL\` | 页面缩略图（首页、单机监控等） |
| `HMI\OA0\AdvanPic\`、`TrendPic\`、`AdvTrdSvrCfg\` | 高级画面、趋势与趋势服务配置 |
| `EU.ini`、`resolverConfig*.ini`、`__INFO__\`、`Change\` | 工程辅助配置与变更信息 |

## 画面内容

- **首页页面**：流程图/导航入口，进入单机监控与登录页面。
- **登录页面**：操作员登录界面。
- **单机监控页面**：水箱液位/压力/流量等实时监控与状态显示，通过 InPlant SCADA 的西门子驱动与 S7-1200 通信。

## 说明

- `~publish\PROJECT01\`（运行发布副本）和 `C:\ECSData\PROJECT01\`（运行数据/缓存）由软件在发布或运行时自动生成，不是编辑源，未纳入本工程包；首次打开工程后按需重新“发布运行”。
- 工程内可能保存了实验台设备地址、驱动配置及工程创建者标识（`lmy`）等信息。
- 中控 SCADA 的 `.pic` 画面与 `.dat/.db` 数据库为专有二进制格式，修改请使用 InPlant SCADA 组态环境。
