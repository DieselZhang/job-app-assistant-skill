#!/usr/bin/env python3
"""提取简历文本（PDF / MD / TXT）到 stdout。

用法:
    python3 extract_resume.py <简历文件>

PDF 提取优先级: PyMuPDF(fitz) → pdftotext(poppler) → pypdf
"""
import logging
import os
import subprocess
import sys

logging.basicConfig(level=logging.WARNING, format="[extract_resume] %(levelname)s: %(message)s")


def extract_pdf(path: str) -> str:
    text = ""

    # 1) PyMuPDF
    try:
        import fitz  # type: ignore

        doc = fitz.open(path)
        text = "\n".join(page.get_text() for page in doc)
        doc.close()
    except ImportError:
        logging.warning("PyMuPDF 未安装，跳过 (pip install pymupdf)")
    except Exception as e:  # noqa: BLE001 - 任何失败都回退到下一阶段
        logging.warning("PyMuPDF 提取失败: %s", e)
    if text:
        return text

    # 2) pdftotext (poppler-utils)
    try:
        r = subprocess.run(
            ["pdftotext", path, "-"], capture_output=True, text=True, check=False
        )
        if r.returncode == 0 and r.stdout:
            return r.stdout
        if r.returncode != 0:
            logging.warning("pdftotext 返回非零码 %s: %s", r.returncode, r.stderr.strip())
    except Exception as e:  # noqa: BLE001
        logging.warning("pdftotext 执行失败: %s", e)

    # 3) pypdf
    try:
        from pypdf import PdfReader

        reader = PdfReader(path)
        text = "\n".join((p.extract_text() or "") for p in reader.pages)
    except ImportError:
        logging.warning("pypdf 未安装，跳过 (pip install pypdf)")
    except Exception as e:  # noqa: BLE001
        logging.warning("pypdf 提取失败: %s", e)

    return text


def main() -> None:
    if len(sys.argv) < 2:
        print("用法: extract_resume.py <简历文件>", file=sys.stderr)
        sys.exit(1)

    path = sys.argv[1]
    if not os.path.exists(path):
        print(f"文件不存在: {path}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        text = extract_pdf(path)
        if not text:
            print(
                "简历 PDF 提取失败。请安装依赖：pip install pymupdf "
                "(或安装 poppler-utils 提供 pdftotext)。",
                file=sys.stderr,
            )
            sys.exit(1)
    else:
        with open(path, encoding="utf-8", errors="ignore") as f:
            text = f.read()

    sys.stdout.write(text)


if __name__ == "__main__":
    main()
