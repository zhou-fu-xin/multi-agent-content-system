from rich import print

from agents.planner import PlannerAgent
from agents.researcher import ResearchAgent
from agents.writer import WriterAgent
from agents.visual import VisualAgent
from agents.reviewer import ReviewAgent


planner = PlannerAgent()
researcher = ResearchAgent()
writer = WriterAgent()
visual = VisualAgent()
reviewer = ReviewAgent()


def save_markdown(content):
    with open("output/result.md", "w", encoding="utf-8") as f:
        f.write(content)


def main():
    topic = input("请输入主题：")

    print("\n[cyan]1. Planner Agent 规划任务中...[/cyan]")
    plan = planner.run(topic)

    print("\n[green]2. Research Agent 研究资料中...[/green]")
    research = researcher.run(topic)

    print("\n[yellow]3. Writer Agent 生成正文中...[/yellow]")
    article = writer.run(topic, plan, research)

    print("\n[magenta]4. Visual Agent 生成视觉建议中...[/magenta]")
    visual_result = visual.run(article)

    content = f"""
# 多 Agent 内容生产结果

---

## 一、任务规划

{plan}

---

## 二、研究资料

{research}

---

## 三、正文内容

{article}

---

## 四、视觉建议

{visual_result}
"""

    print("\n[red]5. Review Agent 审核优化中...[/red]")
    final_result = reviewer.run(content)

    save_markdown(final_result)

    print("\n[bold green]生成完成！[/bold green]")
    print("结果已保存到 output/result.md")


if __name__ == "__main__":
    main()