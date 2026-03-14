# Homework Killer

智能代写作业 Skill - 按题目顺序回答，支持LaTeX公式和Jupyter代码，自动生成takeaway学习笔记。

## 功能特点

- ✅ **按顺序答题**：严格按照作业题目顺序逐一回答
- ✅ **避免重复**：避免重复内容，相似计算直接给结论
- ✅ **像人一样**：不多写作业，只回答作业要求的题目
- ✅ **格式规范**：数学公式用LaTeX，代码用Jupyter
- ✅ **智能格式**：根据题型自动选择输出格式
- ✅ **文献管理**：自动检测缺失文献，生成not_found.md
- ✅ **学习笔记**：自动生成takeaway，包含知识点和公式推导

## 目录结构

```
homework_killer/
├── skill.json           # skill配置
├── prompt.md           # 主提示词
├── README.md           # 说明文档
├── templates/          # 题型模板
│   ├── homework_template.tex
│   ├── coding_template.ipynb
│   └── takeaway.md
└── utils/              # 工具脚本
    ├── file_scanner.py
    ├── question_parser.py
    ├── format_converter.py
    └── knowledge_extractor.py
```

## 支持的文件类型

| 类型 | 扩展名 |
|------|--------|
| PDF | .pdf |
| Word | .doc, .docx |
| PowerPoint | .ppt, .pptx |
| Excel | .xls, .xlsx |
| 文本 | .txt, .md, .tex |
| Jupyter | .ipynb |

## 使用方法

1. 将skill安装到Claude Code
2. 运行skill并指定作业文件夹和输出文件夹
3. 按提示选择题目文件
4. 等待生成作业PDF和Takeaway

## 题型支持

| 题型 | 识别特征 | 输出格式 |
|------|----------|----------|
| 数学计算题 | 计算、求、证明、推导 | LaTeX → PDF |
| 论文阅读 | 阅读、文献、论文、摘要 | LaTeX → PDF |
| 编程题 | 代码、编程、实现、Python | Jupyter → PDF |
| 问卷调查 | 问卷、调查、访谈 | LaTeX → PDF |

## 输出文件

- `作业X_solution.pdf` - 作业答案
- `作业X_solution.tex` - LaTeX源文件（如有）
- `Takeaway_课程名.md` - 学习笔记
- `not_found.md` - 缺失文献清单（如有）

## 工具脚本

### file_scanner.py
扫描作业文件夹，列出所有文件。

```bash
python utils/file_scanner.py /path/to/homework
```

### question_parser.py
解析作业文件，提取题目信息。

```bash
python utils/question_parser.py "题目内容"
```

### format_converter.py
转换文件格式。

```bash
python utils/format_converter.py /path/to/file.pdf
```

### knowledge_extractor.py
从题目和解答中提取知识点。

## 依赖工具

- `pdftotext` - PDF文本提取
- `pandoc` - 文档格式转换
- `xelatex` - LaTeX编译
- `jupyter` - Jupyter Notebook转换

## 安装依赖

```bash
# Windows (使用Chocolatey)
choco install pandoc
choco install texlive

# Python包
pip install jupyter nbconvert
```

## 注意事项

1. 确保作业文件夹包含所有需要的文献
2. 缺失文献会记录在`not_found.md`中
3. LaTeX编译需要安装TeX Live或MiKTeX
4. Jupyter转PDF需要安装相关依赖

## 示例

输入：
```
作业文件夹：C:\Users\XXX\作业1
输出文件夹：C:\Users\XXX\作业1_输出
```

输出：
```
作业1_输出/
├── 作业1_solution.pdf
├── 作业1_solution.tex
├── Takeaway_抽样调查.md
└── not_found.md (如有缺失文献)
```

## License

MIT
