from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile
import argparse
import xml.etree.ElementTree as ET


WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def node_text(node: ET.Element) -> str:
    parts: list[str] = []
    for text_node in node.iter(f"{WORD_NS}t"):
        if text_node.text:
            parts.append(text_node.text)
    return "".join(parts).strip()


def extract_docx(input_path: Path, output_path: Path) -> None:
    if not input_path.exists():
        raise FileNotFoundError(f"输入 Word 文件不存在：{input_path}")
    with ZipFile(input_path) as archive:
        xml = archive.read("word/document.xml")
    root = ET.fromstring(xml)
    body = root.find(f"{WORD_NS}body")
    if body is None:
        raise ValueError(f"Word 文档缺少正文节点：{input_path}")
    lines: list[str] = []
    for index, child in enumerate(list(body), 1):
        tag = child.tag.split("}", 1)[-1]
        if tag == "p":
            text = node_text(child)
            if text:
                lines.append(f"[{index:03d}] {text}")
        elif tag == "tbl":
            rows: list[list[str]] = []
            for table_row in child.findall(f".//{WORD_NS}tr"):
                cells = [node_text(cell) for cell in table_row.findall(f"./{WORD_NS}tc")]
                if any(cells):
                    rows.append(cells)
            if rows:
                lines.append(f"[{index:03d}] <TABLE>")
                for row in rows:
                    lines.append(" | ".join(row))
    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract paragraphs and tables from a .docx file.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    extract_docx(args.input, args.output)
    print(f"已提取 Word 内容：{args.output}")


if __name__ == "__main__":
    main()
