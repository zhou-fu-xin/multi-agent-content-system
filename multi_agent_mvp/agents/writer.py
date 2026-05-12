from utils.llm import ask_llm


class WriterAgent:

    def run(self, topic, plan, research):
        prompt = f"""
你是 Writer Agent。

主题：
{topic}

规划：
{plan}

研究：
{research}

请生成：
1. 标题
2. 引言
3. 正文
4. 总结

要求逻辑清晰、专业。
"""

        return ask_llm(prompt)