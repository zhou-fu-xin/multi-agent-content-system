# Multi-Agent Content Generation MVP

一个可直接运行的 AI 多 Agent 内容生产系统。

## 功能
- Planner Agent：任务规划
- Research Agent：资料研究
- Writer Agent：正文生成
- Visual Agent：视觉建议
- Review Agent：内容审核

## 安装依赖

```bash
pip install -r requirements.txt
```

## 配置 API KEY

将 `.env.example` 重命名为 `.env`：

```bash
OPENAI_API_KEY=你的KEY
```

## 运行

```bash
python main.py
```

输入主题后，系统会自动生成 Markdown 内容。

输出文件：

```bash
output/result.md
```