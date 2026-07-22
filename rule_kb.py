#!/usr/bin/env python3
"""
Rule KB - A tiny question-answering tool over local Markdown and PDF files.

Uses TF-IDF over document chunks. No external dependencies beyond the
Python standard library and an optional pypdf install for PDF support.

Usage:
    python rule_kb.py --build
    python rule_kb.py --query "why no gBS in SMM"
    python rule_kb.py --interactive
"""

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

try:
    from pypdf import PdfReader
    PYPDF_AVAILABLE = True
except Exception:
    PYPDF_AVAILABLE = False

try:
    from pdfminer.pdfpage import PDFPage
    from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
    from pdfminer.converter import TextConverter
    from pdfminer.layout import LAParams
    from io import StringIO
    PDFMINER_AVAILABLE = True
except Exception:
    PDFMINER_AVAILABLE = False

DEFAULT_RULE_DIRS = [
    r"C:\Users\sunil\.windsurf\rules",
    r"C:\Users\sunil\.windsurf\.windsurf\rules",
    r"C:\Users\sunil\.codeium\windsurf\memories",
    r"C:\Users\sunil\rule_kb_webdocs",
    r"D:\Spec",
]
DEFAULT_INDEX = Path(__file__).with_suffix(".json")
PDF_CACHE_FILE = Path(__file__).with_suffix(".pdf_cache.json")


def tokenize(text: str) -> list[str]:
    """Lowercase, drop non-alphanumerics, keep word tokens."""
    return re.findall(r"[a-z0-9_]+", text.lower())


def load_markdown_files(paths: list[str | Path]) -> list[tuple[Path, str]]:
    """Collect all .md files under the given paths."""
    seen = set()
    results = []
    for p in paths:
        path = Path(p)
        if not path.exists():
            continue
        if path.is_file() and path.suffix.lower() == ".md":
            files = [path]
        else:
            files = sorted(path.rglob("*.md"))
        for f in files:
            if f in seen:
                continue
            seen.add(f)
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                text = f.read_text(encoding="utf-8-sig")
            results.append((f, text))
    return results


def load_pdf_cache() -> dict:
    """Load cached PDF extraction results keyed by absolute file path."""
    if not PDF_CACHE_FILE.exists():
        return {}
    try:
        with open(PDF_CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_pdf_cache(cache: dict) -> None:
    """Save cached PDF extraction results."""
    try:
        with open(PDF_CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Warning: failed to save PDF cache: {e}", file=sys.stderr)


def load_pdf_pages(paths: list[str | Path]) -> list[tuple[str, str, str]]:
    """Extract text from all PDF pages under the given paths.

    Returns a list of (source, header, content) tuples where source is the
    PDF path with page number and header names the page.

    PDF extraction results are cached by file mtime so repeated builds do not
    re-extract unchanged PDFs.
    """
    cache = load_pdf_cache()
    new_cache = {}
    seen_files = set()
    results = []
    for p in paths:
        path = Path(p)
        if not path.exists():
            continue
        if path.is_file() and path.suffix.lower() == ".pdf":
            files = [path]
        else:
            files = sorted(path.rglob("*.pdf"))
        for f in files:
            if f in seen_files:
                continue
            seen_files.add(f)
            key = str(f.resolve())
            mtime = f.stat().st_mtime
            cached = cache.get(key)
            if cached and cached.get("mtime") == mtime:
                print(f"Using cached PDF: {f} ...", file=sys.stderr)
                pages = cached.get("pages", [])
            else:
                print(f"Extracting PDF: {f} ...", file=sys.stderr)
                pages = []
                for i, text in _extract_pdf_pages(f):
                    pages.append([i, text])
            new_cache[key] = {"mtime": mtime, "pages": pages}
            for i, text in pages:
                if text and text.strip():
                    source = f"{f} (page {i})"
                    header = f"Page {i}"
                    results.append((source, header, text.strip()))
    save_pdf_cache(new_cache)
    return results


def _extract_pdf_pages(path: Path):
    """Yield (page_number, text) for a single PDF using available extractors.

    Primary: pdfminer.six (memory-efficient, good spacing).
    Fallback: pypdf.
    """
    if PDFMINER_AVAILABLE:
        try:
            yield from _pdfminer_extract(path)
            return
        except Exception as e:
            print(f"pdfminer failed for {path}: {e}; trying pypdf fallback.", file=sys.stderr)

    if PYPDF_AVAILABLE:
        try:
            yield from _pypdf_extract(path)
            return
        except Exception as e:
            print(f"pypdf failed for {path}: {e}", file=sys.stderr)

    print(f"Warning: no PDF extractor available for {path}", file=sys.stderr)


def _pdfminer_extract(path: Path):
    """Yield (page_number, text) using pdfminer.six."""
    rsrcmgr = PDFResourceManager()
    laparams = LAParams()
    with open(path, "rb") as f:
        for i, page in enumerate(PDFPage.get_pages(f, check_extractable=False), start=1):
            output = StringIO()
            device = TextConverter(rsrcmgr, output, laparams=laparams)
            interpreter = PDFPageInterpreter(rsrcmgr, device)
            try:
                interpreter.process_page(page)
                text = output.getvalue()
                if text:
                    yield i, text
            except Exception as e:
                print(f"Error extracting page {i} of {path}: {e}", file=sys.stderr)
            finally:
                device.close()
                output.close()


def _pypdf_extract(path: Path):
    """Yield (page_number, text) using pypdf (fallback)."""
    reader = PdfReader(str(path))
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text()
        except Exception as e:
            print(f"Error extracting page {i} of {path}: {e}", file=sys.stderr)
            continue
        yield i, text


def split_by_headers(text: str) -> list[tuple[str, str]]:
    """Split markdown text by headers, return (header_line, body) chunks."""
    text = text.replace("\r\n", "\n")
    parts = re.split(r"\n(?=#{1,6}\s)", text)
    chunks = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        lines = part.split("\n")
        if lines and re.match(r"#{1,6}\s", lines[0]):
            header = lines[0].strip()
            body = "\n".join(lines[1:]).strip()
        else:
            header = ""
            body = part
        for para in re.split(r"\n\s*\n", body):
            para = para.strip()
            if para:
                chunks.append((header, para))
    return chunks


def build_chunks(paths: list[str | Path]) -> list[dict]:
    """Load Markdown and PDF files and chunk them; deduplicate by content."""
    seen = set()
    chunks = []

    # Markdown: chunk by headers and paragraphs
    for f, text in load_markdown_files(paths):
        rel = str(f)
        for header, para in split_by_headers(text):
            key = (header, para)
            if key in seen:
                continue
            seen.add(key)
            chunks.append({
                "source": rel,
                "header": header,
                "content": para,
                "text": f"{header} {para}".strip(),
            })

    # PDFs: each page is one chunk
    for source, header, content in load_pdf_pages(paths):
        key = (source, content)
        if key in seen:
            continue
        seen.add(key)
        chunks.append({
            "source": source,
            "header": header,
            "content": content,
            "text": f"{header} {content}".strip(),
        })

    return chunks


def build_index(chunks: list[dict]) -> dict:
    """Build an inverted TF-IDF index."""
    N = len(chunks)
    df = Counter()
    postings = {}
    for i, chunk in enumerate(chunks):
        tokens = tokenize(chunk["text"])
        tf = Counter(tokens)
        for term, count in tf.items():
            if term not in postings:
                postings[term] = []
            postings[term].append((i, count))
            df[term] += 1

    idf = {term: math.log((N + 1) / (df[term] + 1)) + 1 for term in df}

    lengths = [0.0] * N
    for term, docs in postings.items():
        for i, tf in docs:
            lengths[i] += (tf * idf[term]) ** 2
    lengths = [math.sqrt(v) if v else 0.0 for v in lengths]

    return {
        "chunks": [
            {"source": c["source"], "header": c["header"], "content": c["content"]}
            for c in chunks
        ],
        "postings": postings,
        "idf": idf,
        "lengths": lengths,
    }


def save_index(index: dict, path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)


def load_index(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def search(query: str, index: dict, top_k: int = 5) -> list[tuple[int, float]]:
    """Cosine similarity via TF-IDF over the inverted index."""
    tokens = tokenize(query)
    if not tokens:
        return []

    tf = Counter(tokens)
    N = len(index["chunks"])
    q_weights = {}
    for term, count in tf.items():
        if term in index["idf"]:
            q_weights[term] = count * index["idf"][term]

    q_len = math.sqrt(sum(w ** 2 for w in q_weights.values()))
    if q_len == 0:
        return []

    scores = Counter()
    for term, weight in q_weights.items():
        for doc_id, tf in index["postings"][term]:
            scores[doc_id] += weight * tf * index["idf"][term]

    results = []
    for doc_id, score in scores.items():
        denom = q_len * index["lengths"][doc_id]
        if denom:
            results.append((doc_id, score / denom))

    results.sort(key=lambda x: x[1], reverse=True)
    return results[:top_k]


def print_result(doc_id: int, score: float, chunk: dict, max_content: int = 600) -> None:
    print(f"\n[score {score:.3f}] {chunk['source']}")
    if chunk["header"]:
        print(f"  header: {chunk['header']}")
    content = chunk["content"]
    if len(content) > max_content:
        content = content[:max_content] + " ..."
    print(f"  {content}")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Rule KB - Q&A over Markdown rule files")
    parser.add_argument("--dirs", nargs="+", default=DEFAULT_RULE_DIRS,
                        help="Markdown directories to index")
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX,
                        help="Path to index JSON")
    parser.add_argument("--build", action="store_true", help="Build or rebuild index")
    parser.add_argument("-q", "--query", help="Single query string")
    parser.add_argument("-k", type=int, default=5, help="Top-k results")
    parser.add_argument("-i", "--interactive", action="store_true", help="Interactive query loop")
    parser.add_argument("--json", action="store_true", help="Output query results as JSON")
    args = parser.parse_args()

    if args.build:
        print(f"Indexing {len(args.dirs)} directorie(s)...")
        chunks = build_chunks(args.dirs)
        if not chunks:
            print("No Markdown files found.", file=sys.stderr)
            return 1
        index = build_index(chunks)
        save_index(index, args.index)
        print(f"Indexed {len(chunks)} chunks to {args.index}")
        return 0

    if not args.index.exists():
        print(f"Index not found: {args.index}; run with --build first.", file=sys.stderr)
        return 1

    index = load_index(args.index)

    if args.query:
        results = search(args.query, index, top_k=args.k)
        if not results:
            if args.json:
                print(json.dumps({"query": args.query, "results": []}, ensure_ascii=False))
            else:
                print("No relevant results found.")
            return 0
        if args.json:
            output = {
                "query": args.query,
                "results": [
                    {
                        "score": round(score, 6),
                        "source": str(index["chunks"][doc_id]["source"]),
                        "header": index["chunks"][doc_id]["header"],
                        "content": index["chunks"][doc_id]["content"],
                    }
                    for doc_id, score in results
                ],
            }
            print(json.dumps(output, ensure_ascii=False, indent=2))
        else:
            for doc_id, score in results:
                print_result(doc_id, score, index["chunks"][doc_id])
        return 0

    if args.interactive:
        print("Rule KB interactive mode. Type a question, or 'quit' to exit.")
        while True:
            try:
                query = input("\nquery> ").strip()
            except EOFError:
                break
            if query.lower() in ("quit", "exit", "q"):
                break
            if not query:
                continue
            results = search(query, index, top_k=args.k)
            if not results:
                print("No relevant results found.")
                continue
            for doc_id, score in results:
                print_result(doc_id, score, index["chunks"][doc_id])
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
