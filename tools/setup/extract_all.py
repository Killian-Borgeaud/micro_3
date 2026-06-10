"""Extract PDFs in Material/ to sibling .md + .pages/*.png using Docling.

Idempotent: skips a PDF if its sibling .md already exists, unless --force.
Writes per-page markdown with `## Page N` headers and per-page PNGs at ~200dpi.
Flags pages with empty text or high visual content.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import fitz  # PyMuPDF — robust, low-memory page rasterization (avoids docling OOM)
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption


RENDER_SCALE = 2.5  # PyMuPDF zoom; 2.5x ~= 180dpi at 72dpi base
VISUAL_TEXT_THRESHOLD = 200  # chars; below this + has images -> visual marker


def build_converter() -> DocumentConverter:
    opts = PdfPipelineOptions()
    # Page PNGs are rendered separately with PyMuPDF (see render_pages_png).
    # Docling's own high-res page-image generation accumulates every page image
    # in memory and OOMs (std::bad_alloc) on long decks, so keep it OFF here and
    # use docling only for the text/markdown layer.
    opts.generate_page_images = False
    opts.do_formula_enrichment = False
    opts.do_table_structure = True
    opts.do_ocr = False
    return DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)}
    )


def render_pages_png(pdf_path: Path, pages_dir: Path) -> None:
    """Render each page to pages_dir/p{NNN}.png with PyMuPDF, one page at a time
    (low, constant memory). Replaces docling's generate_page_images, which OOMs
    on long decks because it retains every high-res page image at once."""
    doc = fitz.open(str(pdf_path))
    try:
        mat = fitz.Matrix(RENDER_SCALE, RENDER_SCALE)
        for i in range(doc.page_count):
            pix = doc.load_page(i).get_pixmap(matrix=mat)
            pix.save(str(pages_dir / f"p{i + 1:03d}.png"))
            del pix
    finally:
        doc.close()


def find_pdfs(target: Path) -> list[Path]:
    if target.is_file() and target.suffix.lower() == ".pdf":
        return [target]
    return sorted(target.rglob("*.pdf"))


def page_has_images(doc, page_no: int) -> bool:
    for item, _ in doc.iterate_items():
        if not getattr(item, "prov", None):
            continue
        if item.prov[0].page_no != page_no:
            continue
        label = getattr(item, "label", None)
        if label and str(label).lower().endswith("picture"):
            return True
    return False


def extract_pdf(pdf_path: Path, converter: DocumentConverter) -> tuple[int, int, int]:
    """Extract one PDF. Returns (pages, visual_flagged, empty_flagged).

    Crash-proof: PNGs are rendered first with PyMuPDF (never OOMs). Text is
    docling-first, with a PyMuPDF get_text() fallback for any page where
    docling's layout stage OOMs and returns empty — and a full PyMuPDF fallback
    if docling.convert() crashes outright (as it can on a heavy deck).
    """
    md_path = pdf_path.with_suffix(".md")
    pages_dir = pdf_path.with_suffix("").with_name(pdf_path.stem + ".pages")

    # 1) Page PNGs first — never blocked by a later docling failure.
    pages_dir.mkdir(exist_ok=True)
    render_pages_png(pdf_path, pages_dir)

    # 2) PyMuPDF handle for the memory-light text fallback.
    fdoc = fitz.open(str(pdf_path))
    n_pages = fdoc.page_count

    # 3) Best-effort docling text layer; never let its failure abort the page.
    try:
        doc = converter.convert(str(pdf_path)).document
        dpages = set(doc.pages.keys())
    except Exception as e:  # noqa: BLE001 - docling can raise std::bad_alloc as a generic error
        doc, dpages = None, set()
        print(f"  docling text failed ({e}); using PyMuPDF text only")

    md_lines: list[str] = [f"# {pdf_path.stem}", ""]
    visual_flagged = 0
    empty_flagged = 0

    for page_no in range(1, n_pages + 1):
        page_md = ""
        if doc is not None and page_no in dpages:
            page_md = doc.export_to_markdown(page_no=page_no).strip()
        # Fill docling gaps (OOM'd or empty pages) with the PyMuPDF text layer.
        if len(page_md) < VISUAL_TEXT_THRESHOLD:
            ftext = fdoc.load_page(page_no - 1).get_text().strip()
            if len(ftext) > len(page_md):
                page_md = ftext

        markers: list[str] = []
        if not page_md:
            markers.append("*[empty text — see .pages/p{:03d}.png]*".format(page_no))
            empty_flagged += 1
        elif len(page_md) < VISUAL_TEXT_THRESHOLD and doc is not None and page_has_images(doc, page_no):
            markers.append(
                "*[high visual content — prefer .pages/p{:03d}.png]*".format(page_no)
            )
            visual_flagged += 1

        md_lines.append(f"## Page {page_no}")
        md_lines.append("")
        if markers:
            md_lines.extend(markers)
            md_lines.append("")
        if page_md:
            md_lines.append(page_md)
            md_lines.append("")

    fdoc.close()
    md_path.write_text("\n".join(md_lines), encoding="utf-8")
    return n_pages, visual_flagged, empty_flagged


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="PDF file or directory to walk")
    parser.add_argument("--force", action="store_true", help="Re-extract even if .md exists")
    args = parser.parse_args()

    pdfs = find_pdfs(args.target)
    if not pdfs:
        print(f"No PDFs found under {args.target}", file=sys.stderr)
        return 1

    converter = build_converter()

    grand_pages = grand_visual = grand_empty = 0
    skipped = 0
    failed: list[tuple[Path, str]] = []

    for pdf in pdfs:
        md_path = pdf.with_suffix(".md")
        if md_path.exists() and not args.force:
            print(f"SKIP  {pdf.relative_to(args.target.parent if args.target.is_file() else args.target.parent)}  (.md exists)")
            skipped += 1
            continue
        try:
            pages, visual, empty = extract_pdf(pdf, converter)
        except Exception as e:
            failed.append((pdf, str(e)))
            print(f"FAIL  {pdf.name}: {e}")
            continue
        grand_pages += pages
        grand_visual += visual
        grand_empty += empty
        print(
            f"OK    {pdf.name}: {pages} pages, "
            f"{visual + empty} flagged ({visual} visual, {empty} empty)"
        )

    print()
    print(
        f"TOTAL: {grand_pages} pages across {len(pdfs) - skipped - len(failed)} PDFs, "
        f"{grand_visual + grand_empty} flagged ({grand_visual} visual, {grand_empty} empty)"
    )
    if skipped:
        print(f"SKIPPED: {skipped} (sibling .md already exists; use --force to redo)")
    if failed:
        print(f"FAILED: {len(failed)}")
        for pdf, err in failed:
            print(f"  - {pdf}: {err}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
