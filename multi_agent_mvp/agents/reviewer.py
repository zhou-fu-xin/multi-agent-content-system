from utils.llm import ask_llm


class ReviewAgent:

    def run(self, article):
        prompt = f"""
你是 Review Agent。

请对以下内容进行：
1. 逻辑优化
2. 错误检查
3. 语言润色
4. 结构优化

输出最终版本：

{article}
"""

        return ask_llm(prompt)