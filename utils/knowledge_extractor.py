"""
知识点提取工具
从题目和解答中提取知识点，用于生成Takeaway
"""
import re
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class KnowledgePoint:
    """知识点数据结构"""
    concept: str
    definition: str
    intuitive_explanation: str
    formula: str
    derivation: str


class KnowledgeExtractor:
    """知识点提取器"""

    # 常见的数学概念模式
    MATH_PATTERNS = {
        '期望': r'E\s*\[?[^\]]*\]?|期望|Expectation',
        '方差': r'V\s*\[?[^\]]*\]?|Var|方差|Variance',
        '均方误差': r'MSE|均方误差|Mean Square Error',
        '偏差': r'Bias|偏差',
        '抽样分布': r'抽样分布|Sampling Distribution',
        '置信区间': r'置信区间|Confidence Interval',
        '选择概率': r'π_\d+|选择概率|Probability of Selection',
    }

    def extract_from_question(self, question_text: str, answer_text: str) -> List[KnowledgePoint]:
        """
        从题目和解答中提取知识点

        Args:
            question_text: 题目文本
            answer_text: 解答文本

        Returns:
            知识点列表
        """
        points = []

        # 提取公式
        formulas = self._extract_formulas(answer_text)

        # 提取概念定义
        concepts = self._extract_concepts(answer_text)

        # 组装知识点
        for concept in concepts:
            if concept in formulas:
                points.append(KnowledgePoint(
                    concept=concept,
                    definition=self._extract_definition(answer_text, concept),
                    intuitive_explanation=self._generate_intuitive_explanation(concept),
                    formula=formulas[concept],
                    derivation=self._extract_derivation(answer_text, concept)
                ))

        return points

    def _extract_formulas(self, text: str) -> Dict[str, str]:
        """提取公式"""
        formulas = {}

        # 提取LaTeX公式
        latex_patterns = [
            r'\$\$([^$]+)\$\$',
            r'\\\[([^\\]+)\\\]',
            r'\$([^$]+)\$',
        ]

        for pattern in latex_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                # 简单分类
                if 'E[' in match or 'E\\[' in match:
                    formulas['期望'] = f"$${match}$$"
                elif 'V[' in match or 'V\\[' in match:
                    formulas['方差'] = f"$${match}$$"
                elif 'MSE' in match:
                    formulas['均方误差'] = f"$${match}$$"
                elif 'Bias' in match:
                    formulas['偏差'] = f"$${match}$$"

        return formulas

    def _extract_concepts(self, text: str) -> List[str]:
        """提取概念"""
        concepts = []

        for concept, pattern in self.MATH_PATTERNS.items():
            if re.search(pattern, text):
                concepts.append(concept)

        return concepts

    def _extract_definition(self, text: str, concept: str) -> str:
        """提取定义"""
        # 查找定义语句
        patterns = [
            rf'{concept}.*?[:：](.+?)(?:\n|$|。)',
            rf'{concept}\s+是(.+?)(?:\n|。|$)',
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1).strip()

        return f"{concept}的数学定义"

    def _generate_intuitive_explanation(self, concept: str) -> str:
        """生成直观解释"""
        explanations = {
            '期望': '所有可能结果的平均值，相当于"平均水平"',
            '方差': '数据分散程度的度量，方差越大越不稳定',
            '均方误差': '衡量估计好坏的综合指标，越小越好',
            '偏差': '估计值与真实值的系统性偏差，像打枪总是偏右',
            '抽样分布': '同一抽样方法下，统计量所有可能取值的分布',
            '置信区间': '真值有大概率落在的区间',
            '选择概率': '每个单位被抽入样本的概率',
        }

        return explanations.get(concept, f"理解{concept}的关键")

    def _extract_derivation(self, text: str, concept: str) -> str:
        """提取推导过程"""
        # 查找aligned环境中的推导
        pattern = rf'\\begin\{{aligned\}}(.*?)\\end\{{aligned\}}'
        matches = re.findall(pattern, text, re.DOTALL)

        for match in matches:
            if concept in match or any(k in match for k in ['E[', 'V[', 'MSE']):
                return match.strip()

        return "见教材推导"


def generate_takeaway(
    course_name: str,
    week: int,
    questions: List[Dict],
    knowledge_points: List[KnowledgePoint]
) -> str:
    """
    生成Takeaway内容

    Args:
        course_name: 课程名称
        week: 周数
        questions: 题目列表
        knowledge_points: 知识点列表

    Returns:
        Takeaway内容
    """
    content = f"""# 课程Takeaway：{course_name} 第{week}周

## 一、本周核心概念

"""

    # 添加知识点
    for point in knowledge_points:
        content += f"""### {point.concept}

**定义**：{point.definition}

**直观理解**：{point.intuitive_explanation}

**数学表达**：
{point.formula}

---

"""

    # 添加题目对应知识点
    content += "\n## 二、题目对应的知识点\n\n"

    for i, q in enumerate(questions, 1):
        content += f"""### 题目{i}：{q.get('title', '')}

**涉及知识点**：{', '.join(q.get('points', []))}

"""

        if q.get('derivation'):
            content += f"""**公式推导**：
$$$
\\begin{{aligned}}
{q['derivation']}
\\end{{aligned}}
$$$

"""

        if q.get('conclusion'):
            content += f"""**关键结论**：{q['conclusion']}

---

"""

    # 添加记忆口诀
    content += """
## 三、记忆口诀

```
偏差是方向，方差是分散
MSE加起来，好坏才看全
```

---

## 四、思考题

1. ...
2. ...
"""

    return content


if __name__ == "__main__":
    # 测试
    extractor = KnowledgeExtractor()

    question_text = "计算E[ẟ]和MSE(ẟ)"
    answer_text = r"""
    $E[\hat{\theta}] = \sum P(S)\hat{\theta}_S$
    $\text{MSE} = V[\hat{\theta}] + \text{Bias}^2$
    """

    points = extractor.extract_from_question(question_text, answer_text)
    for p in points:
        print(f"{p.concept}: {p.formula}")
