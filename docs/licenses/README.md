# Third-party notices

The Windows executable bundles the following components. These notices cover the third-party components.

- **Qt 6.12.1, PySide6 Essentials and Shiboken6** from The Qt Company and contributors. Distributed under the [GNU Lesser General Public License, version 3](LGPL-3.0-only.txt), which incorporates terms from the [GNU General Public License, version 3](GPL-3.0-only.txt). [Qt source](https://download.qt.io/archive/qt/6.12/6.12.1/single/) · [Qt for Python source](https://code.qt.io/cgit/pyside/pyside-setup.git/tree/?h=v6.12.1)
- **CPython** from the Python Software Foundation. The Python license is included in the bundle under `licenses/python/LICENSE.txt`.
- **Paramiko** and its Python dependencies (bcrypt, cffi, cryptography, Invoke, pycparser and PyNaCl) support optional SFTP transfers. The build bundles package metadata and license files under the respective `.dist-info` directories, including the PyNaCl notice for libsodium. [Paramiko source](https://github.com/paramiko/paramiko) · [cryptography source](https://github.com/pyca/cryptography) · [PyNaCl source](https://github.com/pyca/pynacl)
- **python-zeroconf 0.154.1** provides local network discovery under the [GNU Lesser General Public License, version 2.1 or later](zeroconf-COPYING.txt). Its [source distribution](https://files.pythonhosted.org/packages/66/84/bfbf32f777495ff9d96aff380570cd1b38e05f8787c0d6d4cc6a144c2033/zeroconf-0.154.1.tar.gz) is available from [PyPI](https://pypi.org/project/zeroconf/0.154.1/).
- **ifaddr 0.2.0** by Stefan C. Mueller provides network interface information under the [MIT License](ifaddr-LICENSE.txt). [Source distribution](https://files.pythonhosted.org/packages/e8/ac/fb4c578f4a3256561548cd825646680edcadb9440f3f68add95ade1eb791/ifaddr-0.2.0.tar.gz) · [PyPI](https://pypi.org/project/ifaddr/0.2.0/)

To use a compatible replacement library, follow the [development setup](../../trimui/README.md), install the replacement in the virtual environment and run `main.py`. To package a replacement build, update the version pin in `requirements.txt` before running `build.ps1`.
