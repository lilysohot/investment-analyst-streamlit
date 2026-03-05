@echo off

:: 打开HTML文件在默认浏览器
start "" "工业富联分析报告.html"

echo 请在浏览器中打开文件后，使用浏览器的"打印"功能，选择"另存为PDF"选项，
echo 然后保存到您指定的位置：C:\Users\admin\Downloads\工业富联分析报告.pdf

echo.
echo 操作步骤：
echo 1. 在浏览器中打开文件后，按下 Ctrl+P 打开打印对话框

echo 2. 在打印对话框中，选择"目标打印机"为"另存为PDF"
echo 3. 点击"保存"按钮，选择保存位置为 C:\Users\admin\Downloads

echo 4. 文件名设置为"工业富联分析报告.pdf"
echo 5. 点击"保存"完成PDF生成

echo.
echo 按任意键退出...
pause > nul
