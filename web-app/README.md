# 公司分析研报助手

基于三维合一投资决策委员会框架的自动化公司分析工具。

## 功能特点

- ✅ 输入公司名称/代码，一键生成研报
- ✅ 三维合一分析框架（芒格视角、产业专家视角、审计专家视角）
- ✅ 自动生成 Markdown 和 HTML 格式报告
- ✅ 数据可视化图表
- ✅ 支持 A 股、港股、美股

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
streamlit run app.py
```

### 3. 访问应用

浏览器打开：http://localhost:8501

## 使用说明

1. 输入公司名称或股票代码
2. 点击"开始分析"按钮
3. 等待分析完成（约 2-3 分钟）
4. 预览报告内容
5. 下载 Markdown 或 HTML 格式报告

## 技术架构

- **前端**：Streamlit
- **分析引擎**：investment-analyst skill
- **数据源**：网络搜索 + 财报数据
- **可视化**：Chart.js

## 目录结构

```
web-app/
├── app.py              # Streamlit 主应用
├── analyzer.py         # 分析引擎
├── data_collector.py   # 数据采集模块
├── report_generator.py # 报告生成模块
├── templates/          # HTML 模板
├── outputs/           # 生成的报告
└── requirements.txt   # 依赖包
```
