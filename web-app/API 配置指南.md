# LLM API 配置指南

本文档指导您如何配置 LLM API 以使用自动分析功能。

---

## 📋 支持的 LLM 提供商

### 1. Claude（推荐）

**优点**：
- ✅ 分析能力强
- ✅ 逻辑推理优秀
- ✅ 中文支持好
- ✅ 适合深度分析

**配置步骤**：

1. 访问 [Anthropic 官网](https://www.anthropic.com/)
2. 注册账号
3. 获取 API Key
4. 在 `config.json` 中配置：
   ```json
   {
     "llm": {
       "provider": "claude",
       "api_key": "sk-ant-xxxxxxxxxxxxx"
     }
   }
   ```

**费用**：约 $0.01-0.03 / 次分析

---

### 2. OpenAI GPT-4

**优点**：
- ✅ 全球最强大的通用 AI
- ✅ 响应速度快
- ✅ 生态系统完善

**配置步骤**：

1. 访问 [OpenAI 官网](https://platform.openai.com/)
2. 注册账号
3. 获取 API Key
4. 在 `config.json` 中配置：
   ```json
   {
     "llm": {
       "provider": "openai",
       "api_key": "sk-xxxxxxxxxxxxx"
     }
   }
   ```

**费用**：约 $0.03-0.10 / 次分析

---

### 3. 本地 LLM（免费）

**优点**：
- ✅ 完全免费
- ✅ 数据隐私好
- ✅ 无 API 限制

**缺点**：
- ❌ 需要较高硬件配置
- ❌ 分析能力可能较弱

**配置步骤**：

1. 安装 [Ollama](https://ollama.ai/)
2. 下载模型：`ollama pull qwen2.5:72b`
3. 启动服务：`ollama serve`
4. 在 `config.json` 中配置：
   ```json
   {
     "llm": {
       "provider": "local",
       "base_url": "http://localhost:11434"
     }
   }
   ```

**费用**：免费（仅需电费）

---

## 🔑 获取 API Key 的详细说明

### Claude API Key

1. 访问 https://console.anthropic.com/
2. 注册/登录账号
3. 点击 "Get Keys"
4. 创建新密钥
5. 复制密钥到 `config.json`

**注意**：
- 需要绑定信用卡
- 有免费额度（约$5）
- 中国用户可能需要代理

### OpenAI API Key

1. 访问 https://platform.openai.com/api-keys
2. 注册/登录账号
3. 点击 "Create new secret key"
4. 复制密钥到 `config.json`

**注意**：
- 需要绑定信用卡
- 有免费额度（约$5）
- 中国用户可能需要代理

---

## 🛡️ 安全建议

### 1. 不要将 API Key 提交到 Git

```bash
# 将 config.json 添加到 .gitignore
echo "config.json" >> .gitignore
```

### 2. 使用环境变量（可选）

创建 `.env` 文件：
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx
OPENAI_API_KEY=sk-xxxxxxxxxxxxx
```

### 3. 设置使用限额

在 API 提供商控制台设置：
- 每月预算上限
- 每日调用次数限制
- 告警通知

---

## 💰 费用估算

### 典型使用场景

| 场景 | 每次分析 Token | 每次费用 | 每月 100 次 |
|------|---------------|----------|------------|
| Claude Sonnet | ~8000 tokens | $0.02 | $2 |
| GPT-4 Turbo | ~8000 tokens | $0.04 | $4 |
| 本地 LLM | 不限 | $0 | $0 |

### 省钱技巧

1. **使用缓存**：相同公司不重复分析
2. **选择合适模型**：Claude Sonnet 性价比最高
3. **批量分析**：减少 API 调用次数
4. **使用本地模型**：完全免费

---

## ⚙️ 配置文件说明

### config.json 完整示例

```json
{
  "llm": {
    "provider": "claude",
    "api_key": "sk-ant-xxxxxxxxxxxxx",
    "base_url": ""
  },
  "analysis": {
    "default_depth": "standard",
    "include_charts": true,
    "max_retries": 3
  },
  "output": {
    "format": ["md", "html"],
    "output_dir": "outputs"
  }
}
```

### 配置项说明

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `llm.provider` | LLM 提供商 | claude |
| `llm.api_key` | API 密钥 | 必填 |
| `llm.base_url` | 自定义 API 地址 | 可选 |
| `analysis.default_depth` | 默认分析深度 | standard |
| `analysis.include_charts` | 是否包含图表 | true |
| `analysis.max_retries` | 最大重试次数 | 3 |
| `output.format` | 输出格式 | md,html |
| `output.output_dir` | 输出目录 | outputs |

---

## 🧪 测试配置

配置完成后，运行测试：

```bash
python test_llm.py
```

如果看到 "✅ API 配置正确"，说明配置成功！

---

## ❓ 常见问题

### Q1: API Key 无效？

A: 检查以下几点：
1. 密钥是否复制完整
2. 是否有空格或换行
3. 密钥是否过期
4. 账号是否有余额

### Q2: 网络错误？

A: 可能需要：
1. 使用代理
2. 检查防火墙设置
3. 更换 API 提供商

### Q3: 费用过高？

A: 建议：
1. 使用本地 LLM
2. 减少分析频率
3. 设置预算告警
4. 使用更便宜的模型

### Q4: 中国用户如何使用？

A: 推荐方案：
1. 使用国内 API（如智谱、通义千问）
2. 使用本地 LLM
3. 使用代理服务

---

## 📞 获取帮助

- 查看项目 README.md
- 查看使用指南.md
- 检查日志文件

---

**祝使用愉快！** 🎉
