"""
格式转换工具
支持多种文件格式的读取和转换
"""
import subprocess
import os
from pathlib import Path
from typing import Optional


class FileConverter:
    """文件格式转换器"""

    @staticmethod
    def pdf_to_text(pdf_path: str) -> Optional[str]:
        """
        PDF转文本

        Args:
            pdf_path: PDF文件路径

        Returns:
            文本内容
        """
        try:
            result = subprocess.run(
                ['pdftotext', pdf_path, '-'],
                capture_output=True,
                text=True,
                encoding='utf-8'
            )
            if result.returncode == 0:
                return result.stdout
        except Exception as e:
            print(f"PDF转换失败: {e}")
        return None

    @staticmethod
    def docx_to_text(docx_path: str) -> Optional[str]:
        """
        DOCX转文本

        Args:
            docx_path: DOCX文件路径

        Returns:
            文本内容
        """
        try:
            result = subprocess.run(
                ['pandoc', '-f', 'docx', '-t', 'plain', docx_path],
                capture_output=True,
                text=True,
                encoding='utf-8'
            )
            if result.returncode == 0:
                return result.stdout
        except Exception as e:
            print(f"DOCX转换失败: {e}")
        return None

    @staticmethod
    def tex_to_pdf(tex_path: str, output_path: str) -> bool:
        """
        LaTeX编译为PDF

        Args:
            tex_path: LaTeX文件路径
            output_path: 输出文件夹路径

        Returns:
            是否成功
        """
        try:
            result = subprocess.run(
                ['xelatex', '-output-directory', output_path, tex_path],
                capture_output=True,
                timeout=60
            )
            return result.returncode == 0
        except Exception as e:
            print(f"LaTeX编译失败: {e}")
            return False

    @staticmethod
    def ipynb_to_pdf(ipynb_path: str, output_path: str) -> bool:
        """
        Jupyter Notebook转PDF

        Args:
            ipynb_path: ipynb文件路径
            output_path: 输出文件夹路径

        Returns:
            是否成功
        """
        try:
            result = subprocess.run(
                ['jupyter', 'nbconvert', '--to', 'pdf',
                 '--output-dir', output_path, ipynb_path],
                capture_output=True,
                timeout=60
            )
            return result.returncode == 0
        except Exception as e:
            print(f"Jupyter转换失败: {e}")
            return False

    @staticmethod
    def read_text(file_path: str) -> Optional[str]:
        """
        读取文本文件

        Args:
            file_path: 文件路径

        Returns:
            文本内容
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='gbk') as f:
                    return f.read()
            except Exception as e:
                print(f"读取文件失败: {e}")
        return None


def detect_file_type(file_path: str) -> str:
    """
    检测文件类型

    Args:
        file_path: 文件路径

    Returns:
        文件类型
    """
    ext = Path(file_path).suffix.lower()
    type_map = {
        '.pdf': 'pdf',
        '.doc': 'docx',
        '.docx': 'docx',
        '.ppt': 'pptx',
        '.pptx': 'pptx',
        '.xls': 'xlsx',
        '.xlsx': 'xlsx',
        '.txt': 'text',
        '.md': 'text',
        '.tex': 'tex',
        '.ipynb': 'ipynb'
    }
    return type_map.get(ext, 'unknown')


def read_file(file_path: str) -> Optional[str]:
    """
    读取文件（自动检测格式）

    Args:
        file_path: 文件路径

    Returns:
        文本内容
    """
    file_type = detect_file_type(file_path)
    converter = FileConverter()

    if file_type == 'pdf':
        return converter.pdf_to_text(file_path)
    elif file_type == 'docx':
        return converter.docx_to_text(file_path)
    elif file_type in ['text', 'tex']:
        return converter.read_text(file_path)
    else:
        print(f"不支持的文件类型: {file_type}")
        return None


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python format_converter.py <文件路径>")
        sys.exit(1)

    text = read_file(sys.argv[1])
    if text:
        print(text[:500])  # 打印前500字符
