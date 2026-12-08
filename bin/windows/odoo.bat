@echo off
setlocal
for %%I in ("%~dp0..\..") do set "ROOT=%%~fI"
if not defined ODOO_PYTHON set "ODOO_PYTHON=%ROOT%\.venv\Scripts\python.exe"
if not defined ODOO_ENTRYPOINT set "ODOO_ENTRYPOINT=%ROOT%\src\odoo\odoo-bin"
if not defined ODOO_CONFIG set "ODOO_CONFIG=%ROOT%\odoo.cfg"

if not exist "%ODOO_PYTHON%" (
    echo Python not found: "%ODOO_PYTHON%" 1>&2
    exit /b 1
)
if not exist "%ODOO_ENTRYPOINT%" (
    echo Odoo not found: "%ODOO_ENTRYPOINT%" 1>&2
    exit /b 1
)
if not exist "%ODOO_CONFIG%" (
    echo Configuration not found: "%ODOO_CONFIG%" 1>&2
    exit /b 1
)

pushd "%ROOT%" || exit /b 1
"%ODOO_PYTHON%" "%ODOO_ENTRYPOINT%" -c "%ODOO_CONFIG%" %*
set "RC=%ERRORLEVEL%"
popd
exit /b %RC%
