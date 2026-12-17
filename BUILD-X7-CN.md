<!-- Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only). -->
# OpenTX 2.3.15-CN 编译说明 · R2 大标题版

适用于 FrSky Taranis Q X7 ACCST，目标为 `opentx-x7`。这是个人简体中文构建。以 [OpenTX release/2.3.15](https://github.com/opentx/opentx/releases/tag/release%2F2.3.15) 提交 `1004ef7c88d3ae04d542867f204c160dd8b2ca8c` 为基础。固件版本后缀为 `-CN`，保留上游基线标识。程序代码遵循 GPLv2，见根目录 LICENSE。

## 编译

已测试 Ubuntu 22.04 / WSL、CMake 3.22.1、GNU Arm Embedded 10.3.1、Python 3.10.12。建议把源码解压在 Linux 主目录的无空格路径中。从含本文件的目录执行以下命令。安装工具链会占用几 GB 磁盘空间。

```bash
sudo apt-get update
sudo apt-get install build-essential cmake git unzip python3-venv python3-dev libgtest-dev googletest gcc-arm-none-eabi binutils-arm-none-eabi libnewlib-dev libnewlib-arm-none-eabi libstdc++-arm-none-eabi-dev libstdc++-arm-none-eabi-newlib
python3 -m venv "$HOME/venv-x7cn"
source "$HOME/venv-x7cn/bin/activate"
python3 -m pip install Pillow==9.5.0 lxml==6.2.1 PyYAML==6.0.5
bash build-x7-cn.sh
```

脚本会重新生成字表、配置 X7 目标、编译并报告文件校验值。输出为 `build-x7-cn/firmware.bin` 和 `build-x7-cn/firmware.elf`。脚本不访问遥控器。为方便比对，默认采用本次发布的 UTC 时间戳。如需记录自己的构建时间，可运行 `SOURCE_DATE_EPOCH=$(date +%s) bash build-x7-cn.sh`。不同工具链可能导致二进制不同。

脚本给出完整的 CMake 选项。主机程序使用 EN 作为语言基础，在编译时叠加简体中文。保留原有协议名称、按键、模型名称编码和英文语音资源。X7 保留内置 PXX1、D8 选项、全局变量、通道覆盖、直升机功能、百分比一位小数和无模型脚本的 Lua 配置。此构建只针对主机 firmware 目标。不要使用 X7 ACCESS 配置。

## 字库和界面

- `radio/util/x7cn/zh_CN.txt` 是 UTF-8 词表。`>` 表示缩进，`~` 保留前导图标，`|` 分隔固定字节宽度选项。枚举项目的次序要与上游完全一致。修改词条后重新编译，并检查不同条件下的显示宽度。
- `radio/util/x7cn/generate.py` 从 [缝合像素字体 2026.11.10](https://github.com/TakWolf/fusion-pixel-font/releases/tag/2026.11.10) 的 8 px 和 12 px 等宽简体中文 BDF 中选取字形。原字体及许可见同目录的 font8 和 font12，字形遵循 SIL OFL 1.1。生成的 `radio/src/translations/x7cn.h` 和 `x7cn_font.inc` 一并提供。
- 每个汉字占用 8 或 12 像素字格，笔画最多占 7×7 或 11×11，留 1 像素间隔。主机不需要从 SD 卡加载字体。仅菜单词表支持这些字形。用户输入、模型名称、脚本和文件名没有获得通用中文输入或 UTF-8 渲染能力。
- 主要设置页每屏 4 行。R2 版本将输入、输出、曲线、混控、模型选择等列表改成 12 像素标题和 6 行 8 像素表格。输入和曲线的单项编辑页也使用 12 像素中文字格。通道和混控监视保留每组 8 路，编号、名称和数值统一用 5 像素高的小字。若弹窗带标题、显示 SD 文件或文字太长，会采用原来的紧凑行距。数值、协议缩写和同一行并列的小按钮继续使用小字号。
- 改动集中在 `radio/src/gui/128x64`、`radio/src/gui/common/stdlcd`、`radio/src/gui/navigation/navigation_x7.cpp` 和翻译表。EEPROM 版本为 219。未修改射频协议实现或模型结构。

## 离线复测

在上述 Python 环境中执行以下命令。测试直接在 Unicorn 中执行 firmware.elf 的 ARM 代码，调用默认模型初始化和菜单绘制例程，使用模拟内存并跳过 LCD 对比度的 SPI 写入。PNG 来自 128×64 帧缓冲区，放大、加色便于查看。

```bash
python3 -m pip install unicorn==2.1.4 pyelftools==0.33
mkdir -p ui-check
cd ui-check
python3 ../radio/util/x7cn/test/verify.py ../build-x7-cn
python3 ../radio/util/x7cn/test/preview.py ../build-x7-cn
python3 ../radio/util/x7cn/test/tables.py ../build-x7-cn
```

如需生成与第一版的对照图，从同一测试目录先运行 `python3 ../radio/util/x7cn/test/compare.py 旧版编译目录`，再运行 `python3 ../radio/util/x7cn/test/compare.py ../build-x7-cn new`。测试用的通道输出为合成数据。

这些检查覆盖字表、标题像素、菜单正反向滚动、通道分组和弹窗返回值。不会发送射频信号，不会访问个人模型。原项目 Qt / GoogleTest 套件未运行。仍需在实机上核对按键、屏幕、模型输出、报警和失控保护。
