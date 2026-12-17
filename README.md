# OpenTX 中文菜单 · FrSky Q X7 ACCST

给 **128 × 64 单色屏** 的 Taranis Q X7 加上简体中文菜单。常用设置和页标题采用 12 像素字格，表格用滚轮上下浏览。字形随固件内置，无需另装字库。

**仅适用于 FrSky Taranis Q X7 ACCST，固件目标为 `opentx-x7`。** 如果版本页显示 `opentx-x7access`，请勿刷入。这个社区版本基于 OpenTX 2.3.15，由 Norinco-Type95 于 2026-12-17 修改，与 OpenTX 和 FrSky 官方发行版分开维护。

**[下载 R2 固件包](https://github.com/Norinco-Type95/opentx-x7-cn/releases/download/v2.3.15-cn-r2/opentx-x7-2.3.15-CN-R2-firmware.zip)** · [发布说明、源码及校验值](https://github.com/Norinco-Type95/opentx-x7-cn/releases/tag/v2.3.15-cn-r2) · [编译与复测](BUILD-X7-CN.md)

> **许可提示**　OpenTX 和中文程序改动采用 GPLv2。上游所含的部分 ST 驱动另受 Liberty V2 的芯片使用与源码再分发条款约束，尚未确认与 GPLv2 合并发行的授权例外。请在使用或再分发前阅读[组件许可与风险说明](docs/x7-cn/LICENSING.md)。

## R2 屏幕效果

左边是第一版中文菜单，右边是 R2。依次为混控、通道监视、输入编辑和教练设置。图像取自固件模拟运行时的帧缓冲区，通道数值为模拟数据。

![左侧为第一版，右侧为 R2。标题变大后，混控表每屏显示六行，通道监视仍能同时看到八路。](docs/x7-cn/comparison.png)

| 页面 | 显示和操作 |
| --- | --- |
| 设置、输入编辑 | 12 像素中文标签，每屏 4 行 |
| 输入、混控、曲线、输出等列表 | 12 像素固定标题，每屏 6 行，光标移出可见区域时列表跟随滚动 |
| 通道监视、混控监视 | 12 像素反白标题，每组 8 路，共 4 组 |

[浏览 24 张预览](docs/x7-cn/preview.png) · [查看各页标题](docs/x7-cn/titles.png) · [查看滚动到末行的效果](docs/x7-cn/last.png)

界面保留部分英文缩写、数值和紧凑按钮。中文仅覆盖内置菜单词表。模型名称、文件名、Lua 字符串和语音包仍沿用原有机制。

## 刷入前请核对

以下步骤适用于**已运行 OpenTX 2.3.15** 的 Q X7 ACCST，模型与设置格式为 EEPR 219。仍在使用 2.2.x 时，请先了解[上游 2.3 数据迁移说明](https://www.open-tx.org/2019/09/27/opentx-2.3.0)，保留原版备份。

1. 让模型断电，确认遥控器电量充足。正常开机后长按 MENU，按 PAGE 找到版本页，核对机型、版本及编译选项。本包启用 D8 和通道覆盖，Lua 配置为 `NO_MODEL_SCRIPTS`。若需要 EU 或模型脚本等不同选项，请先查看[构建配置](build-x7-cn.sh)。
2. 解压固件包，核对 `opentx-x7-2.3.15-CN-R2.bin` 的 SHA-256。关机并拔掉 USB，将两根水平微调同时推向中间，开机进入 [OpenTX Bootloader](https://github.com/opentx/opentx/wiki/Bootloaders) 后接 USB。
3. 将 Taranis 盘里的 `FIRMWARE.BIN` 和 `EEPROM.BIN` 复制到电脑单独的备份目录。另行备份 SD 卡。遇到格式化提示请取消。
4. 在 [OpenTX Companion 2.3.15](https://www.open-tx.org/2022/04/22/opentx-2.3.15) 选择正确的 Q X7 配置，通过 **Write Firmware to Radio** 写入解压出的 BIN，保留兼容性检查。只更新主程序。不要刷 Bootloader、内置模块或恢复 EEPROM。遇到不兼容提示请停止。
5. 等待写入完成，安全弹出后拔掉 USB，正常开机。版本页仍显示 `OpenTX 2.3.15-CN`。在主画面短按 MENU，再按 PAGE 到“混控”，可通过大标题和每屏 6 行识别 R2。若提示清空设置，请停止并核对备份。
6. 断开电机动力，逐个核对通道方向、行程、混控、油门锁、报警与失控保护。按设备手册完成地面测试后再飞行。需要回退时，用同样的主机写入流程选用刷前备份的同版本固件。

解压后 BIN 的 SHA-256 为

```text
f8f47b9d986953efe2d80ac981505d148559dc482bf42e74c1928feb48d56165
```

## 验证范围

- 干净环境重新编译后，BIN 与发布文件逐字节一致。一台 Q X7 ACCST 完成主程序写入和两次回读校验，引导区和 EEPROM 与刷前一致。
- [设置页测试](docs/x7-cn/checks.txt)覆盖 13 页、233 个光标位置和 15 次弹窗选择。[列表测试](docs/x7-cn/tables.txt)覆盖 11 页、405 个光标位置，以及通道分组切换。
- 模拟测试和闪存回读不能验证实际模型、射频链路或飞行表现。请自行完成实机检查。

## 源码、致谢与许可

本仓库从 [OpenTX 2.3.15 源码快照](https://github.com/opentx/opentx/tree/1004ef7c88d3ae04d542867f204c160dd8b2ca8c) 开始，保留[原项目介绍](README.upstream.md)和[贡献者名单](CREDITS.txt)。本地基线提交与上游提交的哈希不同。中文构建保留上游基线标识 `1004ef7c`，通过 `-CN` 后缀区分。发布标签为 `v2.3.15-cn-r2`。

OpenTX 及本项目的程序改动按 [GNU GPL 第 2 版](LICENSE) 提供，不附带担保。中文点阵 **X7 Han** 是从 [Fusion Pixel Font](https://github.com/TakWolf/fusion-pixel-font) 选取、转换的独立字形数据，按 SIL OFL 1.1 提供。原字库及所含字体的署名和许可见 [8 px](radio/util/x7cn/font8/) 和 [12 px](radio/util/x7cn/font12/)。其余第三方组件保留各自许可。再分发时请保留相应声明，并为固件提供完整对应源码。
