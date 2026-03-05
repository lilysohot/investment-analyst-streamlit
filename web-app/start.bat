@echo off
chcp 65001 >nul
echo ========================================
echo   公司分析研报助手 - 启动脚本
echo ========================================
echo.

echo 正在启动应用...
echo.
echo 访问地址：http://localhost:8501
echo 按 Ctrl+C 可停止服务
echo.
echo ========================================
echo.

streamlit run app.py
