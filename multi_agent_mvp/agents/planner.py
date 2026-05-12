from utils.llm import ask_llm


class PlannerAgent:

    def run(self, topic):
        prompt = f"""
你是 Planner Agent。

请围绕主题：{topic}

输出：
1. 内容目标
2. 内容结构
3. 每部分任务

使用结构化输出。
"""

        return ask_llm(prompt)