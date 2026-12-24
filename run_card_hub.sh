#!/usr/bin/env bash
# ========================================================
# Streamlit 學術卡片中心啟動腳本 (macOS / Linux)
# ========================================================

export PYTHONDONTWRITEBYTECODE=1
export PYTHONIOENCODING=utf-8

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "========================================================"
echo "  Streamlit 學術卡片中心啟動中 [Academic Card Hub]"
echo "========================================================"

# 虛擬環境自動偵測
THESIS_ENV=""
PYTHON_CMD=""

if [ -f "$HOME/.venvs/thesis_env/bin/python" ]; then
    THESIS_ENV="$HOME/.venvs/thesis_env"
    PYTHON_CMD="$THESIS_ENV/bin/python"
    echo "[OK] 偵測到集中式虛擬環境: $THESIS_ENV"
elif [ -n "$VIRTUAL_ENV" ] && [ -f "$VIRTUAL_ENV/bin/python" ]; then
    THESIS_ENV="$VIRTUAL_ENV"
    PYTHON_CMD="$THESIS_ENV/bin/python"
    echo "[OK] 偵測到已啟動虛擬環境: $THESIS_ENV"
elif [ -n "$CONDA_PREFIX" ] && [ -f "$CONDA_PREFIX/bin/python" ]; then
    THESIS_ENV="$CONDA_PREFIX"
    PYTHON_CMD="$THESIS_ENV/bin/python"
    echo "[OK] 偵測到已啟動 Conda 環境: $THESIS_ENV"
elif [ -f "$SCRIPT_DIR/.venv/bin/python" ]; then
    THESIS_ENV="$SCRIPT_DIR/.venv"
    PYTHON_CMD="$THESIS_ENV/bin/python"
    echo "[OK] 偵測到專案內虛擬環境: $THESIS_ENV"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="$(command -v python3)"
    echo "[WARN] 未找到 thesis_env，使用系統預設 python3"
else
    echo "[ERROR] 找不到可用的 Python 環境！"
    echo "請確認已建立 $HOME/.venvs/thesis_env 或安裝 Python。"
    exit 1
fi

# 檢查卡片中心主程式路徑 (優先使用七維學術卡片維護中心 card_hub_app.py)
APP_PATH=""
if [ -n "$1" ] && [ -f "$1" ]; then
    APP_PATH="$1"
    shift
fi

if [ -z "$APP_PATH" ]; then
    if [ -f "skills/academic_reading_card/scripts/card_hub_app.py" ]; then
        APP_PATH="skills/academic_reading_card/scripts/card_hub_app.py"
    elif [ -f "card_hub_app.py" ]; then
        APP_PATH="card_hub_app.py"
    elif [ -f "card_hub.py" ]; then
        APP_PATH="card_hub.py"
    elif [ -f "SCRIPTS/card_hub.py" ]; then
        APP_PATH="SCRIPTS/card_hub.py"
    fi
fi

if [ -z "$APP_PATH" ]; then
    echo "[ERROR] 找不到學術卡片中心主程式！"
    echo "請確認 skills/academic_reading_card/scripts/card_hub_app.py 是否存在。"
    exit 1
fi

echo "[啟動資訊]"
echo " - Python 直譯器 : $PYTHON_CMD"
echo " - 卡片中心程式  : $APP_PATH"
echo "========================================================"
echo

"$PYTHON_CMD" -m streamlit run "$APP_PATH" --browser.gatherUsageStats=false "$@"
