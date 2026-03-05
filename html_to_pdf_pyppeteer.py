import asyncio
from pyppeteer import launch

async def html_to_pdf(html_path, pdf_path):
    # 启动浏览器
    browser = await launch(
        headless=True,
        args=['--no-sandbox', '--disable-setuid-sandbox']
    )
    
    # 打开新页面
    page = await browser.newPage()
    
    # 设置页面尺寸
    await page.setViewport({
        'width': 1200,
        'height': 800,
        'deviceScaleFactor': 1,
    })
    
    # 加载本地HTML文件
    await page.goto(f'file:///{html_path.replace("\\", "/")}', waitUntil='networkidle0')
    
    # 等待图表加载完成（给Chart.js一些时间渲染）
    await asyncio.sleep(5)
    
    # 生成PDF
    await page.pdf({
        'path': pdf_path,
        'format': 'A4',
        'printBackground': True,
        'margin': {
            'top': '2.5cm',
            'right': '2cm',
            'bottom': '2.5cm',
            'left': '2cm'
        }
    })
    
    # 关闭浏览器
    await browser.close()

if __name__ == '__main__':
    # 输入HTML文件路径
    html_path = '工业富联分析报告.html'
    
    # 输出PDF文件路径
    pdf_path = 'C:\\Users\\admin\\Downloads\\工业富联分析报告.pdf'
    
    # 运行异步函数
    asyncio.run(html_to_pdf(html_path, pdf_path))
    
    print(f'PDF文件已生成: {pdf_path}')
