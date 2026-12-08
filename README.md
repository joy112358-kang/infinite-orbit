# 无限环绕 · Infinite Orbit

**AI 时代的个人管家 · A personal assistant for the AI era**

一套由手机和独立充电底座组成的桌面设备概念。手机横向扣入磁吸托盘后，App 可进入桌面模式，显示充电状态和 AI 回复，并通过无线充电给手机充电。拿走手机后，底座继续给已连接的设备供电。

A desktop device concept that combines a phone with a standalone charging dock. Snap the phone into the magnetic tray in landscape orientation to display charging status and AI replies in the app. The dock keeps powering connected devices when you lift the phone away.

![手机扣合与分离状态的产品概念图 / Product concept with the phone docked and detached](assets/dock-id-v6.png)

## 项目内容 · Project files

| 内容 · Contents | 文件 · Files |
| --- | --- |
| 产品功能、连接方式、App 下行反馈 / Features, connectivity, and app feedback | [产品功能定义与交互示意 · Product definition and interactive demo](docs/product-definition.html) |
| 托盘、指槽、相机避空与后置接口 / Tray, finger recesses, camera clearance, and rear ports | [结构评审 · Mechanical review](docs/mechanical-review.html) |
| 3D 概念装配 / 3D concept assembly | [STEP 模型 · STEP model](hardware/moon-phase-v6-assembly.step) · [CadQuery 参数源文件 · Parametric CadQuery source](hardware/dock_mechanical_v6.py) |
| 品牌素材 / Brand assets | [品牌预览 · Brand preview](brand/preview.png) · [主标 · Wordmark SVG](brand/logo.svg) · [App 图标 · App icon](brand/app-icon.svg) · [机身应用 · Hardware mockup](brand/dock-brand-mockup.png) |

## 设计定义 · Design specification

- 后置 3 × USB-C + 1 × USB-A。底座使用外置电源，本地处理 PD 协商与保护。

  Three rear USB-C ports and one USB-A port. The dock uses an external power supply and handles PD negotiation and protection locally.
- 已配对的手机扣合后自动连接，蓝牙为默认链路，局域网 Wi-Fi 可选。App 显示功率、告警和执行回执。

  A paired phone reconnects automatically when docked. Bluetooth is the default and local Wi-Fi is optional. The app displays power, alerts, and command confirmations.
- 手机负责录音、播放和联网。云端 AI 回复在 App 内呈现，手机离座后可继续当前会话。

  The phone handles recording, playback, and internet access. Cloud AI responses appear in the app, and the conversation can continue after undocking.
- 有线与无线合计最高 100 W，手机无线充电目标最高 15 W。实际功率、温控及兼容性有待样机验证。

  The combined wired and wireless design limit is 100 W, with up to 15 W targeted for phone charging. Actual power, thermal performance, and compatibility require prototype testing.
- 装配模型尺寸为 170 × 108 × 45.44 mm，含参考手机和内部器件占位。

  The assembly measures 170 × 108 × 45.44 mm, including a reference phone and component placeholders.

## 本地查看与重建 · View and rebuild locally

下载仓库后，在浏览器直接打开功能定义页可切换扣合、AI 回复、云端离线和离座示例。示意仅使用本地模拟数据。结构评审页也可直接打开。

After downloading the repository, open the product definition in a browser to switch between docked, AI reply, cloud offline, and undocked scenarios. The demo uses local mock data. You can also open the mechanical review directly.

重建 STEP 需要 Python 3.12 和 CadQuery。脚本在同目录生成装配文件。

Rebuilding the STEP model requires Python 3.12 and CadQuery. The script writes the assembly alongside itself.

```bash
python -m pip install cadquery==2.8.0
python hardware/dock_mechanical_v6.py
```

项目处于概念设计阶段。目前提供结构模型、设计文档、视觉素材和 App 状态示意。原理图、PCB、固件、原生 App 和云端服务尚未实现。整机和机身应用效果图采用生成式可视化，结构尺寸以 CAD 与评审图为准。

This project is at the concept design stage. It includes mechanical models, design documentation, artwork, and an app-state demo. Schematics, PCB designs, firmware, native apps, and cloud services have yet to be implemented. Product and branding images are generated visualizations. Refer to the CAD model and review diagrams for dimensions.

## 许可 · Licenses

CadQuery 源文件和交互脚本采用 [Apache-2.0](LICENSE)。设计文档、CAD 模型和视觉素材采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。详见 [许可范围 · License scope](LICENSES.md)。

The CadQuery source and demo scripts are licensed under [Apache-2.0](LICENSE). Design documents, CAD models, and artwork are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [许可范围 · License scope](LICENSES.md) for details.
