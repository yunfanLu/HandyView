<p align="center">
  <img src="icon_text.png" height=100>
</p>

## <div align="center"><b><a href="README.md">English</a> | <a href="README_CN.md">简体中文</a></b></div>

> ✅ **The top goal of this fork is out-of-the-box compatibility on modern systems and current Python.** Verified working:
>
> - **UI framework migrated PyQt5 → PySide6 (Qt6)**, removing the problem that PyQt5 has no prebuilt wheel / cannot build on new environments;
> - **Native Windows 11 on ARM64 (Snapdragon) support** via native ARM64 Python 3.12 + PySide6, instead of the crashing x64-emulated Qt5; x64 Windows, macOS and Linux remain supported;
> - **Updated for current dependencies**: Pillow 13 (`Image.Resampling`), NumPy 2 and the Qt6 Multimedia API changes;
> - **More robust startup**: the main window opens with no image / an empty folder, plus one-click launchers `运行HandyView.bat` and `HandyView.vbs`;
> - Passes `compileall` and an offscreen smoke test (launch, browsing, zoom, tab switching, two-view comparison).
>
> Runtime: **Python 3.10 – 3.13**; dependencies in [`requirements.txt`](./requirements.txt) (`PySide6`, `Pillow`, `imagehash`).

> 🍴 **Actively maintained fork**: This repository is forked from the original project [xinntao/HandyView](https://github.com/xinntao/HandyView), which has not been maintained for years. It is maintained by [**@yunfanLu**](https://github.com/yunfanLu); issues, dependency updates, packaging and releases will continue here. Credits for the original idea, features, icons and code go to the original author. This fork keeps the MIT license.

<div align="center">

[![download](https://img.shields.io/github/downloads/yunfanLu/HandyView/total)](https://github.com/yunfanLu/HandyView/releases)
![visitors](https://visitor-badge.glitch.me/badge?page_id=yunfanLu/HandyView)
[![license](https://img.shields.io/github/license/yunfanLu/HandyView)](https://github.com/yunfanLu/HandyView/blob/master/LICENSE)
[![fork](https://img.shields.io/badge/fork-xinntao%2FHandyView-blue)](https://github.com/xinntao/HandyView)
[![PyPI](https://img.shields.io/pypi/v/handyview)](https://pypi.org/project/handyview/)

 </div>

<div align="center">

  🔻[**Executable files (fork releases)**](https://github.com/yunfanLu/HandyView/releases) **|** 🔧[**Installation**](#-Installation)  **|** 📕[**使用说明**](docs) **|** 🧬[**Upstream project**](https://github.com/xinntao/HandyView)
 </div>

HandyView is a **handy image viewer** for convenient viewing and comparing. It is developed with PySide6 (Qt6; earlier versions used PyQt5).

---

```Handy``` *Series*: &emsp;&emsp;
<img src="https://github.com/xinntao/HandyView/blob/master/icon.png" alt="HandyView Icon" width="36" height="36"> [HandyView](https://github.com/xinntao/HandyView) &emsp; <img src="https://github.com/xinntao/HandyFigure/blob/master/icon.png" alt="HandyFigure Icon" width="36" height="36"> [HandyFigure](https://github.com/xinntao/HandyFigure) &emsp; <img src="https://github.com/xinntao/HandyCrawler/blob/master/icon.png" alt="HandyCrawler Icon" width="36" height="36"> [HandyCrawler](https://github.com/xinntao/HandyCrawler)
&emsp; <img src="https://github.com/xinntao/HandyWriting/blob/master/icon.png" alt="HandyWriting Icon" width="36" height="36"> [HandyWriting](https://github.com/xinntao/HandyWriting)


## 🔧 Installation

### <img src="https://upload.wikimedia.org/wikipedia/commons/8/8d/Windows_darkblue_2012.svg" alt="Windows" height="28">

1. Download the pre-compiled executable zip file from [this fork's release page](https://github.com/yunfanLu/HandyView/releases). Early fork releases may not have new binaries yet; in that case run from source as described below, or use the older binaries on the [upstream release page](https://github.com/xinntao/HandyView/releases).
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

> **Windows 11 on ARM (Snapdragon / ARM64) note**: PyQt5 only ships x64 Qt 5.15.2 binaries, which segfault when creating a `QApplication` under the x64 emulation layer on ARM64 Windows, and there is no ARM64 PyQt5 wheel (building from source requires a local Qt/qmake). This fork migrates the UI to **PySide6 (Qt6), which provides native ARM64 wheels**. A recommended ARM64 setup with [uv](https://docs.astral.sh/uv/):
>
> ```powershell
> uv venv --python cpython-3.12.15-windows-aarch64-none .venv
> uv pip install --python .venv\Scripts\python.exe -r requirements.txt
> .venv\Scripts\python.exe -m handyview.handyviewer [image_path]
> ```
>
> On Windows you can also just double-click **`运行HandyView.bat`** in the repository root (it creates the environment automatically and keeps a console for logs), or use the console-less **`HandyView.vbs`**. Both accept an image/folder dropped onto the icon.

2. Run

    ```bash
    python -m handyview.handyviewer [image_path]
    ```

## :sparkles: Features

- Switch among images **with fixed zoom ration**, which is useful when comparing image details. (Unfortunately, I cannot find such a image viewer and this is the initial motivation to develop HandyView).
- Various comparison modes.
- Show basic image information, *e.g.*, image path, shape, size, color type, zoom ration, etc.
- Show the position and color in the current mouse cursor.
- Draw rectangles on images and show the start and end position.

## :eyes: Screenshot

- Current screenshot

<p align="center">
  <img src="assets/screenshot.png" height="400">
</p>

- Switch among images with **fixed zoom ratio**

<p align="center">
  <img src="assets/hv_switch.gif" height="400">
</p>

- Compare images in two-column or three-column modes

<p align="center">
  <img src="assets/hv_cmp.gif" height="400">
</p>

- Show the position and color of the current mouse cursor

<p align="center">
  <img src="assets/hv_mousemove.gif" height="400">
</p>

- Draw rectangles and show the start and end positions

<p align="center">
  <img src="assets/hv_rect.gif" height="400">
</p>

## Compile to executable program

For Windows and MacOS users, you can find the instructions of compiling the executable program from [how-to-build](how_to_build.md).

## :book: Document (On the way)

The basic operation (such as shortcut keys) could be found in the *Help* button in the toolbar.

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

## :scroll: License and Acknowledgement

This project is released under the [MIT license](./LICENSE).

### Icons

I have used the icons from [flaticon](www.flaticon.com). The following are the source links.

| Icon | Link | Icon | Link | Icon |Link|
| :--- | :---:        |     :---      | :---: | :---        |     :---:      |
| <img src="icons/open.png" height="32" alt="Open">  | [Open](https://www.flaticon.com/free-icon/open_3143203?term=file%20open&page=1&position=1) | <img src="icons/history.png" height="32" alt="History">|[History](https://www.flaticon.com/free-icon/timer_2921268) | <img src="icons/refresh.png" height="32" alt="Refresh"> |[Refresh](https://www.flaticon.com/free-icon/reuse_3299869?term=refresh&page=1&position=16) |
| <img src="icons/index.png" height="32" alt="Index">  | [Index](https://www.flaticon.com/free-icon/index_2807595?term=index&page=1&position=8) | <img src="icons/include.png" height="32" alt="Include"> |[Include](https://www.flaticon.com/free-icon/add_2921226) | <img src="icons/exclude.png" height="32" alt="Exclude">|[Exclude](https://www.flaticon.com/free-icon/remove_2921203) |
| <img src="icons/compare.png" height="32" alt="Compare">  | [Compare](https://www.flaticon.com/free-icon/file_748614?term=compare&page=1&position=17) | <img src="icons/clear_comparison.png" height="32" alt="Clear comparison"> |[Clear comparison](https://www.flaticon.com/free-icon/eraser_3277337?term=clear&page=1&position=5) |<img src="icons/instructions.png" height="32" alt="Help">  |[Help](https://www.flaticon.com/free-icon/information-point_4231321?term=help&page=1&position=87&page=1&position=87)|
| <img src="icons/main_canvas.png" height="32" alt="Main canvas">  | [Main canvas](https://www.flaticon.com/free-icon/image_3603103) | <img src="icons/compare_canvas.png" height="32" alt="Compare canvas"> |[Compare canvas](https://www.flaticon.com/free-icon/portraits_3603402) |  <img src="icons/preview_canvas.png" height="32" alt="Preview canvas">  |[Preview canvas](https://www.flaticon.com/free-icon/pieces_3603403)|
| <img src="icons/fingerprint.png" height="32" alt="Fingerprint">  | [Fingerprint](https://www.flaticon.com/free-icon/fingerprint_2313448?term=fingerprint&page=1&position=7) | <img src="icons/auto_zoom.png" height="32" alt="auto zoom"> | [Auto Zoom](https://www.flaticon.com/premium-icon/target_4723850?term=target%20lens&page=1&position=5&page=1&position=5&related_id=4723850&origin=search)  |  | |
| <img src="icons/image.png" height="32" alt="auto image"> | [Image](https://www.flaticon.com/free-icon/image_1829589) | <img src="icons/crop.png" height="32" alt="crop">  | [Crop](https://www.flaticon.com/free-icon/crop_3342178)   | <img src="icons/video.png" height="32" alt="video"> | [Video](https://www.flaticon.com/free-icon/facebook_4406124) |

(pip install pyqt5 -i <http://mirrors.xxx.com/pypi/simple/> --trusted-host mirrors.xxx.com)

## :e-mail: Contact

If you have any question, please open an issue or email `xintao.wang@outlook.com`.
