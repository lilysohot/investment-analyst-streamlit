@echo off
chcp 65001 >nul
echo ========================================
echo   VS Code 调试环境检查
echo ========================================
echo.

echo [1/3] 检查 Python 环境...
python --version
if errorlevel 1 (
    echo ❌ 错误：未找到 Python
    pause
    exit /b 1
)
echo ✅ Python 环境正常
echo.

echo [2/3] 检查 debugpy 模块...
python -c "import debugpy; print('debugpy 版本：', debugpy.__version__)" 2>nul
if errorlevel 1 (
    echo ⚠️  debugpy 未安装，正在安装...
    pip install debugpy
    if errorlevel 1 (
        echo ❌ debugpy 安装失败
        pause
        exit /b 1
    )
)
echo ✅ debugpy 已安装
echo.

echo [3/3] 检查 Streamlit...
python -c "import streamlit; print('Streamlit 版本：', streamlit.__version__)" 2>nul
if errorlevel 1 (
    echo ⚠️  Streamlit 未安装，正在安装...
    pip install streamlit
    if errorlevel 1 (
        echo ❌ Streamlit 安装失败
        pause
        exit /b 1
    )
)
echo ✅ Streamlit 已安装
echo.

echo ========================================
echo   ✅ 调试环境检查完成！
echo ========================================
echo.
echo 下一步：
echo 1. 在 VS Code 中打开项目
echo 2. 按 Ctrl+Shift+D 打开调试面板
echo 3. 选择 "Streamlit: 公司分析研报助手"
echo 4. 按 F5 启动调试
echo 5. 在代码中设置断点（点击行号左侧）
echo.
echo 详细说明请查看：.vscode\调试指南.md
echo.
pause
