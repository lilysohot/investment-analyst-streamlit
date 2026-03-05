@echo off
chcp 65001 >nul
echo ========================================
echo   公司分析研报助手 - 安装脚本
echo ========================================
echo.

echo [1/3] 检查 Python 环境...
python --version
if errorlevel 1 (
    echo 错误：未找到 Python 环境，请先安装 Python 3.8+
    pause
    exit /b 1
)
echo ✓ Python 环境正常
echo.

echo [2/3] 安装依赖包...
pip install -r requirements.txt
if errorlevel 1 (
    echo 错误：依赖安装失败
    pause
    exit /b 1
)
echo ✓ 依赖安装完成
echo.

echo [3/3] 创建输出目录...
if not exist "outputs" mkdir outputs
echo ✓ 输出目录已创建
echo.

echo ========================================
echo   安装完成！
echo ========================================
echo.
echo 运行方式：
echo   1. 运行 start.bat 启动应用
echo   2. 或在命令行执行：streamlit run app.py
echo.
echo 访问地址：http://localhost:8501
echo.
pause
