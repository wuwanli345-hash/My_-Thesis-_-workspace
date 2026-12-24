@echo off
chcp 65001 >nul
title Streamlit 學術卡片中心 - Academic Reading Card Hub

set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONIOENCODING=utf-8"

echo ========================================================
echo   Streamlit 學術卡片中心啟動中 [Academic Card Hub]
echo ========================================================
echo.

REM 1. 切換至專案根目錄
cd /d "%~dp0"

REM 2. 虛擬環境自動偵測 (優先支援集中式 thesis_env 或專案環境)
set "THESIS_ENV="
set "PYTHON_CMD="

if exist "%USERPROFILE%\.venvs\thesis_env\python.exe" (
    set "THESIS_ENV=%USERPROFILE%\.venvs\thesis_env"
    set "PYTHON_CMD=%USERPROFILE%\.venvs\thesis_env\python.exe"
    echo [OK] 偵測到集中式虛擬環境: %USERPROFILE%\.venvs\thesis_env
    goto :ENV_FOUND
)

if defined VIRTUAL_ENV (
    if exist "%VIRTUAL_ENV%\python.exe" (
        set "THESIS_ENV=%VIRTUAL_ENV%"
        set "PYTHON_CMD=%VIRTUAL_ENV%\python.exe"
        echo [OK] 偵測到已啟動虛擬環境: %VIRTUAL_ENV%
        goto :ENV_FOUND
    )
)

if defined CONDA_PREFIX (
    if exist "%CONDA_PREFIX%\python.exe" (
        set "THESIS_ENV=%CONDA_PREFIX%"
        set "PYTHON_CMD=%CONDA_PREFIX%\python.exe"
        echo [OK] 偵測到已啟動 Conda 環境: %CONDA_PREFIX%
        goto :ENV_FOUND
    )
)

if exist "%~dp0.venv\python.exe" (
    set "THESIS_ENV=%~dp0.venv"
    set "PYTHON_CMD=%~dp0.venv\python.exe"
    echo [OK] 偵測到專案內虛擬環境: %~dp0.venv
    goto :ENV_FOUND
)

if exist "%USERPROFILE%\anaconda3\envs\thesis_env\python.exe" (
    set "THESIS_ENV=%USERPROFILE%\anaconda3\envs\thesis_env"
    set "PYTHON_CMD=%USERPROFILE%\anaconda3\envs\thesis_env\python.exe"
    echo [OK] 偵測到 Anaconda 環境: %USERPROFILE%\anaconda3\envs\thesis_env
    goto :ENV_FOUND
)

if exist "%USERPROFILE%\miniconda3\envs\thesis_env\python.exe" (
    set "THESIS_ENV=%USERPROFILE%\miniconda3\envs\thesis_env"
    set "PYTHON_CMD=%USERPROFILE%\miniconda3\envs\thesis_env\python.exe"
    echo [OK] 偵測到 Miniconda 環境: %USERPROFILE%\miniconda3\envs\thesis_env
    goto :ENV_FOUND
)

for %%P in (python.exe) do (
    if exist "%%~$PATH:P" (
        set "PYTHON_CMD=%%~$PATH:P"
        echo [WARN] 未找到 thesis_env，使用系統預設 Python: %%~$PATH:P
        goto :ENV_FOUND
    )
)

:ENV_FOUND
if not defined PYTHON_CMD (
    echo [ERROR] 找不到可用的 Python 環境！
    echo 請確認已建立 %USERPROFILE%\.venvs\thesis_env 或安裝 Python.
    echo.
    pause
    exit /b 1
)

REM 3. 補齊 Windows DLL 與執行檔路徑 (避免 Conda 與 C 擴充模組載入失敗)
if defined THESIS_ENV (
    set "PATH=%THESIS_ENV%;%THESIS_ENV%\Scripts;%THESIS_ENV%\Library\bin;%THESIS_ENV%\Library\usr\bin;%THESIS_ENV%\Library\mingw-w64\bin;%PATH%"
)

REM 4. 驗證 Streamlit 是否已安裝
"%PYTHON_CMD%" -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo [ERROR] 於目前環境未安裝 streamlit 套件！
    echo 請先於終端機執行: "%PYTHON_CMD%" -m pip install streamlit
    echo.
    pause
    exit /b 1
)

REM 5. 檢查卡片中心主程式路徑 (優先使用七維學術卡片維護中心 card_hub_app.py)
set "APP_PATH="

REM 若使用者有傳入自訂 py 檔案參數
if not "%~1"=="" (
    if exist "%~1" (
        set "APP_PATH=%~1"
    )
)

if not defined APP_PATH (
    if exist "skills\academic_reading_card\scripts\card_hub_app.py" (
        set "APP_PATH=skills\academic_reading_card\scripts\card_hub_app.py"
    ) else if exist "card_hub_app.py" (
        set "APP_PATH=card_hub_app.py"
    ) else if exist "card_hub.py" (
        set "APP_PATH=card_hub.py"
    ) else if exist "SCRIPTS\card_hub.py" (
        set "APP_PATH=SCRIPTS\card_hub.py"
    )
)

if not defined APP_PATH (
    echo [ERROR] 找不到學術卡片中心主程式！
    echo 請確認 skills\academic_reading_card\scripts\card_hub_app.py 或 card_hub.py 是否存在.
    echo.
    pause
    exit /b 1
)

echo [啟動資訊]
echo  - Python 直譯器 : %PYTHON_CMD%
echo  - 卡片中心程式  : %APP_PATH%
echo ========================================================
echo.

"%PYTHON_CMD%" -m streamlit run "%APP_PATH%" --browser.gatherUsageStats=false %*
if not errorlevel 1 goto :SUCCESS

echo.
echo [ERROR] Streamlit 執行異常終止 [Exit code: %ERRORLEVEL%]

:SUCCESS
pause
