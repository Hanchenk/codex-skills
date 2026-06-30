from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile
import argparse
import xml.etree.ElementTree as ET

from docx import Document
from PIL import Image


WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DRAWING_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def count_manual_page_breaks(docx_path: Path) -> int:
    with ZipFile(docx_path) as archive:
        xml = archive.read("word/document.xml")
    root = ET.fromstring(xml)
    return sum(1 for br in root.iter(f"{WORD_NS}br") if br.attrib.get(f"{WORD_NS}type") == "page")


def count_embedded_images(docx_path: Path) -> int:
    with ZipFile(docx_path) as archive:
        media_entries = [name for name in archive.namelist() if name.startswith("word/media/")]
        xml = archive.read("word/document.xml")
    root = ET.fromstring(xml)
    blips = list(root.iter(f"{DRAWING_NS}blip"))
    return max(len(media_entries), len(blips))


def verify_screenshots(screenshot_dir: Path, expected_count: int) -> list[str]:
    screenshots = sorted(screenshot_dir.glob("*.png"))
    if len(screenshots) != expected_count:
        raise AssertionError(f"截图数量应为 {expected_count}，实际为 {len(screenshots)}。目录：{screenshot_dir}")
    report: list[str] = []
    for screenshot in screenshots:
        with Image.open(screenshot) as image:
            width, height = image.size
        if width < 1200 or height < 900:
            raise AssertionError(f"截图尺寸不足：{screenshot}，实际 {width}x{height}")
        if screenshot.stat().st_size < 50000:
            raise AssertionError(f"截图文件过小，疑似空白：{screenshot}，大小 {screenshot.stat().st_size}")
        report.append(f"{screenshot.name}: {width}x{height}, {screenshot.stat().st_size} bytes")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify screenshot-backed Word bid document.")
    parser.add_argument("docx", type=Path)
    parser.add_argument("screenshot_dir", type=Path)
    parser.add_argument("--expected-screenshots", type=int, required=True)
    parser.add_argument("--min-characters", type=int, default=35000)
    args = parser.parse_args()
    if not args.docx.exists():
        raise FileNotFoundError(f"投标文件不存在：{args.docx}")
    document = Document(args.docx)
    manual_breaks = count_manual_page_breaks(args.docx)
    embedded_images = count_embedded_images(args.docx)
    character_count = sum(len(paragraph.text) for paragraph in document.paragraphs)
    screenshot_report = verify_screenshots(args.screenshot_dir, args.expected_screenshots)
    if manual_breaks != 0:
        raise AssertionError(f"投标文件包含手动分页符：{manual_breaks}")
    if embedded_images < args.expected_screenshots:
        raise AssertionError(f"嵌入图片数量不足：{embedded_images}")
    if character_count < args.min_characters:
        raise AssertionError(f"正文规模不足：{character_count}")
    print("验证通过")
    print(f"手动分页符：{manual_breaks}")
    print(f"嵌入图片数：{embedded_images}")
    print(f"段落数：{len(document.paragraphs)}")
    print(f"表格数：{len(document.tables)}")
    print(f"正文字符数：{character_count}")
    for line in screenshot_report:
        print(f"- {line}")


if __name__ == "__main__":
    main()
