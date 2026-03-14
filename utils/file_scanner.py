"""
文件扫描工具
扫描作业文件夹，列出所有文件
"""
import os
from pathlib import Path
from typing import List, Dict


def scan_folder(folder_path: str) -> Dict[str, List[str]]:
    """
    扫描文件夹，按文件类型分类

    Args:
        folder_path: 文件夹路径

    Returns:
        按类型分类的文件字典
    """
    supported_types = {
        'pdf': ['.pdf'],
        'doc': ['.doc', '.docx'],
        'ppt': ['.ppt', '.pptx'],
        'xls': ['.xls', '.xlsx'],
        'text': ['.txt', '.md'],
        'tex': ['.tex'],
        'ipynb': ['.ipynb']
    }

    result = {k: [] for k in supported_types.keys()}
    result['other'] = []

    folder = Path(folder_path)
    if not folder.exists():
        raise FileNotFoundError(f"文件夹不存在: {folder_path}")

    for file in folder.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            found = False
            for file_type, extensions in supported_types.items():
                if ext in extensions:
                    result[file_type].append(str(file.name))
                    found = True
                    break
            if not found:
                result['other'].append(str(file.name))

    return result


def format_file_list(files: Dict[str, List[str]]) -> str:
    """
    格式化文件列表用于显示

    Args:
        files: 文件字典

    Returns:
        格式化的字符串
    """
    output = ["作业文件夹内容：\n"]

    for file_type, file_list in files.items():
        if file_list:
            output.append(f"\n【{file_type.upper()}文件】")
            for f in file_list:
                output.append(f"  - {f}")

    return "\n".join(output)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python file_scanner.py <文件夹路径>")
        sys.exit(1)

    folder = sys.argv[1]
    files = scan_folder(folder)
    print(format_file_list(files))
