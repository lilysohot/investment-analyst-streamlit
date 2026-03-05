import pdfkit

# 输入HTML文件路径
html_path = '工业富联分析报告.html'

# 输出PDF文件路径
pdf_path = 'C:\\Users\\admin\\Downloads\\工业富联分析报告.pdf'

# 转换HTML到PDF
pdfkit.from_file(html_path, pdf_path)

print(f'PDF文件已生成: {pdf_path}')