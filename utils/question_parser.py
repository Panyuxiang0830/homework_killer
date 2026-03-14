"""
题目解析工具
解析作业文件，提取题目信息
"""
import re
from typing import List, Dict


class Question:
    """题目数据结构"""

    def __init__(self, number: int, title: str, content: str, q_type: str):
        self.number = number
        self.title = title
        self.content = content
        self.type = q_type
        self.sub_questions = []
        self.references = []


def detect_question_type(content: str) -> str:
    """
    检测题目类型

    Args:
        content: 题目内容

    Returns:
        题目类型: math, paper, coding, survey
    """
    content_lower = content.lower()

    # 编程题关键词
    coding_keywords = ['代码', '编程', '实现', '程序', 'python', '代码', 'code', 'implement']
    if any(kw in content_lower for kw in coding_keywords):
        return 'coding'

    # 论文阅读题关键词
    paper_keywords = ['阅读', '文献', '论文', '摘要', 'reference', 'paper', '阅读']
    if any(kw in content_lower for kw in paper_keywords):
        return 'paper'

    # 问卷调查题关键词
    survey_keywords = ['问卷', '调查', '访谈', 'survey', 'questionnaire']
    if any(kw in content_lower for kw in survey_keywords):
        return 'survey'

    # 默认为数学计算题
    return 'math'


def parse_questions(text: str) -> List[Question]:
    """
    解析题目文本

    Args:
        text: 题目文本

    Returns:
        题目列表
    """
    questions = []

    # 常见的题目编号模式
    patterns = [
        r'(?:第?\s*)?(\d+)[、．.题\s]*(.+?)(?=\n(?:第?\s*\d+[、．.]|$))',
        r'(\d+)[.、\s]+(.+?)(?=\n\d+[.、]|$)',
        r'Exercise\s*(\d+)[:.]\s*(.+?)(?=Exercise\s*\d+|$)',
    ]

    for pattern in patterns:
        matches = re.findall(pattern, text, re.MULTILINE | re.DOTALL)
        if matches:
            for num, content in matches:
                q_type = detect_question_type(content)
                title = content[:50] + "..." if len(content) > 50 else content
                questions.append(Question(int(num), title, content, q_type))
            break

    return questions


def extract_references(content: str) -> List[str]:
    """
    提取题目中提到的文献

    Args:
        content: 题目内容

    Returns:
        文献列表
    """
    references = []

    # 匹配常见的文献引用格式
    patterns = [
        r'([A-Z][a-z]+ et al\.,?\s*\(\d{4}\))',
        r'([A-Z][a-z]+,\s*[A-Z][a-z]+\s*\(\d{4}\))',
        r'(Lohr.*?Section\s+[\d.]+)',
        r'(Example\s+[\d.]+)',
    ]

    for pattern in patterns:
        matches = re.findall(pattern, content)
        references.extend(matches)

    return list(set(references))


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python question_parser.py <文本内容>")
        sys.exit(1)

    text = sys.argv[1]
    questions = parse_questions(text)
    for q in questions:
        print(f"题目{q.number}: {q.title} [{q.type}]")
