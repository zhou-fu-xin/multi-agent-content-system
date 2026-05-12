from utils.llm import ask_llm


class ResearchAgent:

    def run(self, topic):
        prompt = f"""
你是 Research Agent。

请围绕主题：{topic}

输出：
1. 行业背景
2. 趋势分析
3. 核心观点
4. 可引用数据

内容尽量专业。
"""

        return ask_llm(prompt)