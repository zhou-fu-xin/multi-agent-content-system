from utils.llm import ask_llm


class VisualAgent:

    def run(self, article):
        prompt = f"""
你是 Visual Agent。

根据以下文章：

{article}

输出：
1. PPT 页面建议
2. 配图建议
3. 封面设计建议
4. 流程图建议

风格偏科技感。
"""

        return ask_llm(prompt)