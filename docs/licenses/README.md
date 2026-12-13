# Third-party notices

The Windows executable bundles the following components. These notices cover the third-party components.

- **Qt 6.12.1, PySide6 Essentials and Shiboken6** from The Qt Company and contributors. Distributed under the [GNU Lesser General Public License, version 3](LGPL-3.0-only.txt), which incorporates terms from the [GNU General Public License, version 3](GPL-3.0-only.txt). [Qt source](https://download.qt.io/archive/qt/6.12/6.12.1/single/) · [Qt for Python source](https://code.qt.io/cgit/pyside/pyside-setup.git/tree/?h=v6.12.1)
- **CPython** from the Python Software Foundation. The Python license is included in the bundle under `licenses/python/LICENSE.txt`.
- **pypdfium2 and PDFium**. The bundle includes the distribution’s license texts and PDFium third-party notices under `pypdfium2-5.15.2.dist-info/licenses/`. [pypdfium2 source](https://github.com/pypdfium2-team/pypdfium2) · [PDFium source](https://pdfium.googlesource.com/pdfium/)

To run the app with a compatible replacement Qt build, use the [development setup](../../trimui/README.md), install the replacement Python bindings in the virtual environment and run `main.py`. To package a replacement build, update the version pin in `requirements.txt` before running `build.ps1`.
