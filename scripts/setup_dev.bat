@echo off
rem Set up the fixit development environment on Windows.
rem Usage: scripts\setup_dev.bat  (run it from anywhere, it finds the project root)

setlocal

pushd "%~dp0.." || (
    echo [ERROR] Could not open the project folder.
    exit /b 1
)

echo.
echo === fixit dev setup ===
echo.

rem --- 1. Find Python 3.8 or newer (the "py" launcher first, then "python") ---
set "PYTHON=py -3"
%PYTHON% -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>&1
if not errorlevel 1 goto have_python

set "PYTHON=python"
%PYTHON% -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>&1
if not errorlevel 1 goto have_python

echo [ERROR] Python 3.8 or newer was not found.
echo         Download it from https://www.python.org/downloads/ and tick
echo         "Add python.exe to PATH" in the installer, then run this script again.
popd
exit /b 1

:have_python
echo [1/4] Using Python:
%PYTHON% --version
echo.

rem --- 2. Create the virtual environment (skip it if it already exists) ---
set "VENV=.venv"
if exist "%VENV%\Scripts\python.exe" (
    echo [2/4] Reusing the virtual environment in %VENV%.
) else (
    echo [2/4] Creating the virtual environment in %VENV% ...
    %PYTHON% -m venv "%VENV%"
    if errorlevel 1 (
        echo [ERROR] Could not create the virtual environment. Read the message above.
        popd
        exit /b 1
    )
)
echo.

rem --- 3. Install the project and its dev dependencies ---
echo [3/4] Installing the project with pip install -e ".[dev]" ...
"%VENV%\Scripts\python.exe" -m pip install -e ".[dev]"
if errorlevel 1 (
    echo [ERROR] Could not install the project. Read the message above.
    popd
    exit /b 1
)
echo.

rem --- 4. Run the test suite ---
echo [4/4] Running the tests ...
"%VENV%\Scripts\python.exe" -m pytest
if errorlevel 1 (
    echo [ERROR] Some tests failed. Read the output above, fix the problem
    echo         and run this script again.
    popd
    exit /b 1
)

echo.
echo All done! The virtual environment is in %VENV%.
echo To use it in this terminal, run: %VENV%\Scripts\activate.bat
echo Then try: fixit wc "hello world"
echo.

popd
endlocal
exit /b 0
