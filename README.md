# api.acme.codes documentation
API Documentation of the api available at https://api.acme.codes

The documentaion is published at https://acme.readthedocs.io

Build and release integration is now by explicit builds triggered on readthedocs.io by the account owner.

## Local build

From this directory, with `C:\Python3.11.9\python.exe`:

```
C:\Python3.11.9\python.exe -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\sphinx-build.exe -M html source build
```

The HTML is written to `build\html\index.html`. `make.bat html` works after `.\.venv\Scripts\Activate.ps1`, because that puts `sphinx-build` on `PATH`.
