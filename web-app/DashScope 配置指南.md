# DashScope（通义千问）API 配置指南

**推荐使用 DashScope API - 国内可直接访问，无需代理！**

---

## 🎯 为什么选择 DashScope？

### 优点
- ✅ **国内可直接访问** - 无需代理
- ✅ **中文支持优秀** - 阿里通义千问模型
- ✅ **价格实惠** - 比 Claude/OpenAI 更便宜
- ✅ **速度快** - 国内服务器延迟低
- ✅ **模型强大** - Qwen3.5 性能优秀

### 费用
- **通义千问 Max**：约 ¥0.04/千 tokens
- **单次分析**：约 ¥0.05-0.15
- **新用户**：有免费额度

---

## 📋 配置步骤

### 第一步：获取 API Key

1. 访问阿里云 DashScope 控制台：
   https://dashscope.console.aliyun.com/

2. 登录/注册阿里云账号

3. 开通 DashScope 服务

4. 创建 API Key：
   - 进入"API Key 管理"
   - 点击"创建新的 API Key"
   - 复制生成的密钥（格式：`sk-xxxxxxxxxxxxxxxx`）

### 第二步：配置文件

#### 方式一：Streamlit 界面配置（推荐）

1. 启动应用：`start.bat`
2. 在左侧边栏找到"🔑 API 配置"
3. LLM 提供商选择：`dashscope`
4. 输入 API 密钥（`sk-xxxxxxxxxxxxxxxx`）
5. 点击"保存 API 配置"

#### 方式二：config.json 配置

1. 创建 `config.json` 文件：
```json
{
  "llm": {
    "provider": "dashscope",
    "api_key": "sk-你的 API 密钥",
    "base_url": ""
  }
}
```

2. 保存文件到 `web-app` 目录

### 第三步：测试连接

运行测试脚本：
```bash
python test_llm.py
```

如果看到"✅ API 配置正确"，说明配置成功！

---

## 🧪 使用示例

### 在 Streamlit 中使用

1. 启动应用
2. 配置 DashScope API（见上文）
3. 输入公司名称（如：特变电工）
4. 点击"开始分析"
5. 等待 1-2 分钟
6. 下载报告

### 代码中使用

```python
from llm_client import create_llm_client

# 创建客户端
client = create_llm_client("dashscope", "sk-你的 API 密钥")

# 发送消息
response = client.chat([
    {"role": "user", "content": "你好"}
])

print(response)
```

---

## 💰 费用说明

### 定价模型

| 模型 | 输入价格 | 输出价格 | 推荐场景 |
|------|---------|---------|----------|
| Qwen-Max | ¥0.04/千 tokens | ¥0.12/千 tokens | 复杂分析 |
| Qwen-Plus | ¥0.004/千 tokens | ¥0.012/千 tokens | 日常使用 |
| Qwen-Turbo | ¥0.002/千 tokens | ¥0.006/千 tokens | 快速响应 |

### 单次分析成本

- **输入**：约 1000-2000 tokens
- **输出**：约 3000-5000 tokens
- **总成本**：约 ¥0.05-0.15 / 次

### 免费额度

- **新用户**：赠送一定额度
- **活动**：关注官方活动获取额外额度

---

## ⚙️ 高级配置

### 切换模型

在 `llm_client.py` 中修改：

```python
class DashScopeClient(LLMClient):
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"
        self.model = "qwen-max"  # 修改模型：qwen-max / qwen-plus / qwen-turbo
```

### 自定义 API 地址

如果有特殊需求，可以配置自定义地址：

```json
{
  "llm": {
    "provider": "dashscope",
    "api_key": "sk-xxx",
    "base_url": "https://your-custom-url.com"
  }
}
```

---

## ❓ 常见问题

### Q1: API Key 无效？

**A**: 检查以下几点：
1. 密钥是否复制完整（包含 `sk-` 前缀）
2. 是否有空格或换行
3. 密钥是否已激活
4. 账号是否完成实名认证

### Q2: 余额不足？

**A**: 
1. 登录阿里云控制台
2. 进入"费用中心"
3. 充值账户

### Q3: 服务未开通？

**A**: 
1. 访问 DashScope 控制台
2. 点击"开通服务"
3. 同意服务协议

### Q4: 响应速度慢？

**A**: 
1. 检查网络连接
2. 切换到更快的模型（如 qwen-turbo）
3. 避开使用高峰时段

### Q5: 分析质量不好？

**A**: 
1. 使用更强大的模型（qwen-max）
2. 优化输入数据质量
3. 调整分析提示词

---

## 🔧 故障排查

### 错误：API 密钥不正确

```
解决方案：
1. 检查 config.json 中的 api_key
2. 确保格式正确：sk-xxxxxxxxxxxxxxxx
3. 在控制台验证密钥状态
```

### 错误：网络连接失败

```
解决方案：
1. 检查网络是否通畅
2. 尝试访问 dashscope 官网
3. 检查防火墙设置
```

### 错误：余额不足

```
解决方案：
1. 登录阿里云控制台
2. 查看余额
3. 进行充值
```

### 错误：模型不存在

```
解决方案：
1. 检查 llm_client.py 中的 model 配置
2. 使用正确的模型名称：
   - qwen-max
   - qwen-plus
   - qwen-turbo
```

---

## 📞 获取帮助

### 官方文档
- DashScope 文档：https://help.aliyun.com/zh/dashscope/
- API 参考：https://dashscope.console.aliyun.com/api

### 技术支持
- 阿里云工单：https://workorder.console.aliyun.com/
- 社区论坛：https://developer.aliyun.com/group/

### 项目文档
- 快速入门.md
- 使用指南.md
- API 配置指南.md

---

## 🎉 开始使用

配置完成后，立即体验：

```bash
# 测试连接
python test_llm.py

# 启动应用
start.bat

# 访问：http://localhost:8501
```

**祝您使用愉快！** 🚀
