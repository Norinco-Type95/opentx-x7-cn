# OpenTX Q X7 中文版的组件与许可

本说明对应 2026-12-17 的 R2 发布包。程序基于 [OpenTX 2.3.15](https://github.com/opentx/opentx/tree/1004ef7c88d3ae04d542867f204c160dd8b2ca8c)，由 Norinco-Type95 修改简体中文翻译、菜单布局、构建脚本与界面测试。原始版权、贡献者声明和免责条款保留在对应文件内。固件不附带担保。

## 需要注意的授权范围

OpenTX 和本项目的程序改动按 [GNU GPL 第 2 版](../../LICENSE) 提供。发布页同时提供完整对应源码、字形原始文件、生成器、构建脚本和构建说明。仅更换 GitHub 的仓库类型不会改变许可条件。

OpenTX 上游随附的 STM32F2xx 标准外设库和 STM32 USB 库中有文件标注 **MCD-ST Liberty SW License Agreement V2**。这两项驱动用于 Q X7 的 ST 芯片。该许可限制代码适用的处理器和源码再分发范围。我们尚未确认这些条款与 GPLv2 对组合固件的再分发要求完全兼容，也未找到覆盖此次合并发行的明确例外授权。附带源代码与许可文本不能自动消除这个问题。请勿将根目录的 GPLv2 视为对全部第三方材料的重新授权。涉及再分发或移植时，请先向权利人或专业人士核实。

可查阅 [ST 外设驱动原声明](licenses/STM32F2xx.txt)、[USB 驱动原声明](licenses/STM32-USB.txt)、[Liberty V2 文本](licenses/MCD-ST-Liberty-V2.pdf)及 [ST 社区对该版本的说明](https://community.st.com/stm32-mcus-embedded-software-32/software-license-liberty-v2-111093)。所附 2011 年 11 月 16 日协议取自[外设库 V1.1.0 的存档](https://github.com/MicroFreak/STM32F2xx_StdPeriph_Lib_V1.1.0/blob/master/MCD-ST%20Liberty%20SW%20License%20Agreement%20V2.pdf)，与 [USB 库 V2.2.0 存档](https://github.com/jys0305/STM32_USB-Host-Device_Lib_V2.2.0/blob/master/MCD-ST%20Liberty%20SW%20License%20Agreement%20V2.pdf) 中的文件逐字节一致。

## 字形和其他组件

- **X7 Han** 为独立的 8 和 12 像素点阵子集。2026-12-17 从 Fusion Pixel Font（Copyright © 2022 TakWolf）选取并转换，保留 SIL OFL 1.1。见 [8 像素源字体与声明](../../radio/util/x7cn/font8/)、[12 像素源字体与声明](../../radio/util/x7cn/font12/) 及[生成器](../../radio/util/x7cn/generate.py)。字库中各来源字体的许可一并附上。
- 驱动、运行库和文件系统的声明见 [Arm CMSIS](licenses/ARM-CMSIS.txt)、[CooCox CoOS](licenses/CoOS.txt)、[FatFs](licenses/FatFs.txt)、[Lua](licenses/Lua.txt) 和 [newlib](licenses/newlib.txt)。其他来源和许可见各组件的源码及随附文件。
- [R2 发布页](https://github.com/Norinco-Type95/opentx-x7-cn/releases/tag/v2.3.15-cn-r2)中的固件包随附上述声明和许可副本。使用固件包时可在线查阅[完整说明及相对链接](https://github.com/Norinco-Type95/opentx-x7-cn/blob/v2.3.15-cn-r2/docs/x7-cn/LICENSING.md)。
