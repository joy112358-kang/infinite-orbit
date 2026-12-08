# 无限环绕 · Infinite Orbit

**AI 时代的个人管家**。一套手机与独立充电底座组成的桌面设备概念。手机横向扣入磁吸托盘后，App 可进入桌面模式，显示充电状态和 AI 回复。拿走手机后，底座继续给已连接的设备供电。

![扣合与分离状态的产品概念图](assets/dock-id-v6.png)

## 项目内容

| 内容 | 文件 |
| --- | --- |
| 产品功能、蓝牙与局域网连接、App 下行反馈 | [产品功能定义与交互示意](docs/product-definition.html) |
| 托盘、指槽、相机避空与后置接口 | [结构评审](docs/mechanical-review.html) |
| 3D 概念装配 | [STEP 模型](hardware/moon-phase-v6-assembly.step) · [CadQuery 参数源文件](hardware/dock_mechanical_v6.py) |
| 无限环绕品牌素材 | [品牌预览](brand/preview.png) · [主标 SVG](brand/logo.svg) · [App 图标](brand/app-icon.svg) · [机身应用示意](brand/dock-brand-mockup.png) |

## 设计定义

- 后置 3 × USB-C + 1 × USB-A，底座使用外置电源、独立处理 PD 协商与保护。
- 扣合后通过已配对的蓝牙连接，支持可选的局域网 Wi-Fi，手机 App 显示功率、告警和执行回执。
- 手机负责录音、播放和联网，云端 AI 回复直接在 App 内呈现。手机离座后，可继续当前会话。
- 有线与无线合计最高 100 W，手机无线充电目标最高 15 W。实际功率、温控及兼容性有待样机验证。
- 装配模型尺寸为 170 × 108 × 45.44 mm，含参考手机及内部器件占位。

## 本地查看与重建

下载仓库后，直接在浏览器打开 `docs/product-definition.html` 可切换扣合、AI 回复、云端离线和离座示例。交互只使用本地模拟数据。结构评审也可以直接打开。

重建 STEP 需要 Python 3.12 和 CadQuery。脚本在同目录生成 `Moon-Phase-V6-assembly.step`。

```bash
python -m pip install cadquery==2.8.0
python hardware/dock_mechanical_v6.py
```

本仓库处于概念设计阶段。目前提供结构模型、设计文档、视觉素材和 App 状态示意，原理图、PCB、固件、原生 App 和云端服务尚未实现。机身应用图和整机效果图为生成式可视化，结构尺寸以 CAD 与评审文件为准。

## 许可

CadQuery 源文件和交互脚本采用 [Apache-2.0](LICENSE)。设计文档、CAD 模型和视觉素材按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 分享，归属标注为「无限环绕项目」。完整范围见 [LICENSES.md](LICENSES.md)。
