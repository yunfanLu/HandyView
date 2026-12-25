<p align="center">
  <img src="icon_text.png" height=100>
</p>

## <div align="center"><b><a href="README.md">English</a> | <a href="README_CN.md">简体中文</a></b></div>

> ✅ **本 Fork 的首要目标是“保证开箱即用的兼容性”**：在现代操作系统与新版 Python 上仍能直接运行。已完成并验证：
>
> - **界面框架 PyQt5 → PySide6（Qt6）**：消除 PyQt5 在新环境下无预编译包 / 无法构建的问题；
> - **原生支持 Windows 11 on ARM64（骁龙）**：使用 ARM64 原生 Python 3.12 + PySide6，不再依赖会段错误的 x64 模拟层 Qt5；同时兼容 x64 Windows、macOS 与 Linux；
> - **适配新版依赖**：Pillow 13（`Image.Resampling`）、NumPy 2、Qt6 Multimedia 等 API 变更；
> - **启动更健壮**：无图片/空文件夹也能正常打开主窗口，新增 `运行HandyView.bat` 与 `HandyView.vbs` 一键启动；
> - 已通过 `compileall` 语法检查与离屏冒烟测试（启动、翻页、缩放、切换标签、双栏对比）。
>
> 运行环境：**Python 3.10 – 3.13**，依赖见 [`requirements.txt`](./requirements.txt)（`PySide6`、`Pillow`、`imagehash`）。

> 🍴 **维护中的 Fork**：本仓库 fork 自原作者 [xinntao/HandyView](https://github.com/xinntao/HandyView)。上游项目已多年未维护，此 fork 由 [**@yunfanLu**](https://github.com/yunfanLu) 继续维护，后续会跟进 Issue、依赖升级与打包发布。原项目的功能、图标与代码版权归原作者所有，本仓库沿用 MIT 协议。

<div align="center">

[![download](https://img.shields.io/github/downloads/yunfanLu/HandyView/total)](https://github.com/yunfanLu/HandyView/releases)
![visitors](https://visitor-badge.glitch.me/badge?page_id=yunfanLu/HandyView)
[![license](https://img.shields.io/github/license/yunfanLu/HandyView)](https://github.com/yunfanLu/HandyView/blob/master/LICENSE)
[![fork](https://img.shields.io/badge/fork-xinntao%2FHandyView-blue)](https://github.com/xinntao/HandyView)
[![PyPI](https://img.shields.io/pypi/v/handyview)](https://pypi.org/project/handyview/)

</div>

<div align="center">

  🔻[**下载安装文件（Fork 版）**](https://github.com/yunfanLu/HandyView/releases) **|** 🔧[**安装**](#-安装) **|** 📕[**使用说明**](docs) **|** 🧬[**上游原项目**](https://github.com/xinntao/HandyView)
</div>

HandyView 是一款基于 PySide6（Qt6，早期版本基于 PyQt5）开发的方便的图像查看和比对工具

---

```Handy``` *Series*: &emsp;&emsp;
<img src="https://gitee.com/xinntao/HandyView/raw/master/icon.png" alt="HandyView Icon" width="36" height="36"> [HandyView](https://gitee.com/xinntao/HandyView) &emsp; <img src="https://gitee.com/xinntao/HandyFigure/raw/master/icon.png" alt="HandyFigure Icon" width="36" height="36"> [HandyFigure](https://gitee.com/xinntao/HandyFigure) &emsp; <img src="https://gitee.com/xinntao/HandyCrawler/raw/master/icon.png" alt="HandyCrawler Icon" width="36" height="36"> [HandyCrawler](https://gitee.com/xinntao/HandyCrawler)
&emsp; <img src="https://gitee.com/xinntao/HandyWriting/raw/master/icon.png" alt="HandyWriting Icon" width="36" height="36"> [HandyWriting](https://gitee.com/xinntao/HandyWriting)


## 🔧 安装

### <img src="https://upload.wikimedia.org/wikipedia/commons/8/8d/Windows_darkblue_2012.svg" alt="Windows" height="28">

1. 从本 Fork 的 [release 页面](https://github.com/yunfanLu/HandyView/releases) 下载预编译的可执行文件压缩包（Fork 初期可能尚未发布新 exe，可先用下文的 Python 源码方式运行；旧版安装包仍可在[上游 release](https://github.com/xinntao/HandyView/releases) 下载）。
2. Unzip the file
3. Set HandyView as the default image viewer, so that you can **double-click the image to open** HandyView.

### <img src="https://user-images.githubusercontent.com/11482921/171234862-5a54e430-7c07-4976-9ac8-ce8dbf520a17.png" alt="MacOS" height="24">

1. Download the handyviewer.dmg from the [fork release page](https://github.com/yunfanLu/HandyView/releases) (or the [upstream release page](https://github.com/xinntao/HandyView/releases) for older builds) and install.
2. If you fail to install the app, you may first need to [disable gatekeeper](https://disable-gatekeeper.github.io/) first. You should be aware of the risk of [disabling gatekeeper](https://disable-gatekeeper.github.io/).
3. Set HandyView as the default image viewer (use `cmd+i`), so that you can **double-click the image to open** HandyView.

### <img src="https://upload.wikimedia.org/wikipedia/commons/3/3a/Logo-ubuntu_no%28r%29-black_orange-hex.svg" alt="Ubuntu" height="24">

I used the early version of HandyView on Ubuntu. The current version is not tested on Ubuntu and may be out-of-date.

1. Clone this repo `git clone https://github.com/yunfanLu/HandyView.git`
1. How to double click to open an image
    1. Modify the HandyView.desktop file - *Exec & Icon*
    1. Copy the .desktop file to `/usr/share/applications`
1. How to change the default image viewer
    1. Right click an image
    1. Go to `Properties` -> `Open With`
    1. Choose *HandyView*

### <img src="https://user-images.githubusercontent.com/11482921/171239036-858e2c00-835f-4278-afb4-5b8ac3fe2b65.png" alt="Ubuntu" height="38">

For python user, you can also launch HandyView from the command line:

1. Clone repo and install dependent packages

    ```bash
    git clone https://github.com/yunfanLu/HandyView.git
    cd HandyView
    pip install -r requirements.txt
    ```

2. Run

    ```bash
    python -m handyview.handyviewer [image_path]
    ```

> **Windows 11 on ARM（骁龙 / ARM64）说明**：PyQt5 只提供 x64 的 Qt 5.15.2 二进制，在 ARM64 Windows 的 x64 模拟层下创建 `QApplication` 会直接段错误；PyQt5 也没有 ARM64 wheel（源码编译需要本机 Qt/qmake）。本仓库已将界面层迁移到 **PySide6（Qt6，提供 ARM64 原生 wheel）**。推荐用 uv 建立 ARM64 环境：
>
> ```powershell
> uv venv --python cpython-3.12.15-windows-aarch64-none .venv
> uv pip install --python .venv\Scripts\python.exe -r requirements.txt
> .venv\Scripts\python.exe -m handyview.handyviewer [image_path]
> ```
>
> 也可以直接双击仓库根目录的 **`运行HandyView.bat`**（自动建环境，带控制台日志），或用无控制台窗口的 **`HandyView.vbs`**；两者都支持把图片/文件夹拖到图标上打开。

## :sparkles: 特性

- **固定放大比率**下, 图像切换对比. 能够看出不同方法(不同参数)下复原图像的细微差异
- 显示图像基本信息: 长宽, 尺寸大小; 特别是**鼠标所在位置**的坐标和RGB颜色
- 更丰富实用的**对比模式**. 比如:
    - 我们做实验, 往往会把得到的验证集结果放在**两个文件夹**里面, 比如 Exp_results_1 和 Exp_results_2, 这两个文件夹里面的图像往往是对应的. 那么, 我们希望能够方便快捷地对比这两个文件夹里图像的质量
    - 除了上面提到的**切换图像**来*动态地*对比, 我们也希望能够**双栏/多栏***肩并肩地*对比
- 更加便捷地筛选需要对比的图像. 在实际实验中, 往往会把很多结果放在同一个文件夹里面. 这些图像仅仅是后缀名称不同. 那么我们希望根据后缀的字符来**包含或者剔除**一些对比图像
- 能够在图中画框, 方便地知道所画框的**起始位置**和长宽信息

## :eyes: 展示

- HandyView截图

<p align="center">
  <img src="assets/screenshot.png">
</p>

- **固定放大比率**下, 图像切换对比

<p align="center">
  <img src="assets/hv_switch.gif" height="400">
</p>

- 多视图比较, 双栏、三栏*肩并肩*比较

<p align="center">
  <img src="assets/hv_cmp.gif" height="400">
</p>

- 当移动鼠标, 右侧会显示当前鼠标所在坐标及像素颜色值

<p align="center">
  <img src="assets/hv_mousemove.gif" height="400">
</p>

- 拖动鼠标画框时, 右边会显示框的起始位置和长宽信息

<p align="center">
  <img src="assets/hv_rect.gif" height="400">
</p>

## Compile to executable program

For Windows and MacOS users, you can find the instructions of compiling the executable program from [how-to-build](how_to_build.md).

## :book: 文档 (还在路上...)

基本的操作可以通过 工具栏的 *Help* 按钮来查看

## :hourglass_flowing_sand: TODO list

- [ ] preview mode
- [ ] show zoom info for each folder (store in database)
- [ ] drag together in the multi-view comparison mode
### Editing operation

- [ ] Simple image edit: crop, resize, color conversion, etc
- [ ] Draw rectangular and enlarged the area
- [ ] Make GIF easily

## :books: References

- [Qt for Python (PySide6) doc](https://doc.qt.io/qtforpython-6/)
- [Qt5 doc](https://doc.qt.io/qt-5/)
- [PyQt5 doc](https://doc.qt.io/qtforpython/api.html)
- [Qt Key](https://doc.qt.io/archives/qtjambi-4.5.2_01/com/trolltech/qt/core/Qt.Key.html)

## :scroll: 许可和致谢

本项目使用 [MIT license](./LICENSE).

### 图标

I have used the icons from [flaticon](www.flaticon.com). The following are the source links.

| Icon | Link | Icon | Link | Icon |Link|
| :--- | :---:        |     :---      | :---: | :---        |     :---:      |
| <img src="icons/open.png" height="32" alt="Open">  | [Open](https://www.flaticon.com/free-icon/open_3143203?term=file%20open&page=1&position=1) | <img src="icons/history.png" height="32" alt="History">|[History](https://www.flaticon.com/free-icon/timer_2921268) | <img src="icons/refresh.png" height="32" alt="Refresh"> |[Refresh](https://www.flaticon.com/free-icon/reuse_3299869?term=refresh&page=1&position=16) |
| <img src="icons/index.png" height="32" alt="Index">  | [Index](https://www.flaticon.com/free-icon/index_2807595?term=index&page=1&position=8) | <img src="icons/include.png" height="32" alt="Include"> |[Include](https://www.flaticon.com/free-icon/add_2921226) | <img src="icons/exclude.png" height="32" alt="Exclude">|[Exclude](https://www.flaticon.com/free-icon/remove_2921203) |
| <img src="icons/compare.png" height="32" alt="Compare">  | [Compare](https://www.flaticon.com/free-icon/file_748614?term=compare&page=1&position=17) | <img src="icons/clear_comparison.png" height="32" alt="Clear comparison"> |[Clear comparison](https://www.flaticon.com/free-icon/eraser_3277337?term=clear&page=1&position=5) |<img src="icons/instructions.png" height="32" alt="Help">  |[Help](https://www.flaticon.com/free-icon/information-point_4231321?term=help&page=1&position=87&page=1&position=87)|
| <img src="icons/main_canvas.png" height="32" alt="Main canvas">  | [Main canvas](https://www.flaticon.com/free-icon/image_3603103) | <img src="icons/compare_canvas.png" height="32" alt="Compare canvas"> |[Compare canvas](https://www.flaticon.com/free-icon/portraits_3603402) |  <img src="icons/preview_canvas.png" height="32" alt="Preview canvas">  |[Preview canvas](https://www.flaticon.com/free-icon/pieces_3603403)|
| <img src="icons/fingerprint.png" height="32" alt="Fingerprint">  | [Fingerprint](https://www.flaticon.com/free-icon/fingerprint_2313448?term=fingerprint&page=1&position=7) | <img src="icons/auto_zoom.png" height="32" alt="auto zoom"> | [Auto Zoom](https://www.flaticon.com/premium-icon/target_4723850?term=target%20lens&page=1&position=5&page=1&position=5&related_id=4723850&origin=search)  |  | |

## :e-mail: 联系

若有任何问题, 请提 issue 或者电邮 `xintao.wang@outlook.com`.
