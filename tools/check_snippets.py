#!/usr/bin/env python3
"""Compile every C++ code block in the notebook as a separate translation unit."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

FENCE = re.compile(r"^\s*```\s*([A-Za-z0-9_+.-]*)\s*$")
CPP_LANGS = {"cpp", "c++", "cc", "cxx"}
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*$")


@dataclass
class Block:
    number: int
    heading: str
    start_line: int
    end_line: int
    code: str


def parse_blocks(path: Path) -> list[Block]:
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks: list[Block] = []
    heading = ""
    i = 0
    while i < len(lines):
        h = HEADING.match(lines[i])
        if h:
            heading = h.group(1).strip()
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        lang = m.group(1).lower()
        start = i + 1
        j = i + 1
        while j < len(lines) and not FENCE.match(lines[j]):
            j += 1
        if j >= len(lines):
            raise ValueError(f"unclosed code fence at line {i + 1}")
        if lang in CPP_LANGS:
            code = "\n".join(lines[start:j])
            blocks.append(Block(len(blocks) + 1, heading, i + 1, j + 1, code))
        i = j + 1
    return blocks


def common_context(blocks: list[Block]) -> str:
    if not blocks:
        raise ValueError("no C++ blocks found")
    if "常用类型定义" not in blocks[0].heading and "Common Typedefs" not in blocks[0].heading:
        return ""
    return blocks[0].code


def first_error(stderr: str, temp_dir: Path) -> str:
    for line in stderr.splitlines():
        if "error:" in line:
            return line.replace(str(temp_dir) + os.sep, "").replace(str(temp_dir), "")
    return ""


def compile_one(block: Block, source: str, temp_dir: Path, gxx: str, timeout: int) -> dict:
    stem = f"block_{block.number:03d}"
    src = temp_dir / f"{stem}.cpp"
    obj = temp_dir / f"{stem}.o"
    src.write_text(source, encoding="utf-8")
    cmd = [gxx, "-std=c++17", "-O2", "-Wall", "-Wextra", "-Wpedantic", "-c", str(src), "-o", str(obj)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        rc = proc.returncode
        stderr = proc.stderr
    except subprocess.TimeoutExpired as exc:
        rc = -1
        stderr = f"compile timed out after {timeout}s: {exc}"
    return {
        "number": block.number,
        "heading": block.heading,
        "start_line": block.start_line,
        "end_line": block.end_line,
        "ok": rc == 0,
        "first_error": "" if rc == 0 else first_error(stderr, temp_dir),
        "stderr": stderr,
        "command": cmd,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notebook", type=Path, default=Path(__file__).resolve().parents[1] / "algorithm-notebook-cn.md")
    parser.add_argument("--gxx", default=os.environ.get("CXX", "g++"))
    parser.add_argument("--jobs", type=int, default=min(8, os.cpu_count() or 1))
    parser.add_argument("--context", choices=("common", "none"), default="common",
                        help="prepend the notebook's common typedef block; default: common")
    parser.add_argument("--timeout", type=int, default=120, help="seconds per block")
    parser.add_argument("--json", type=Path, help="write the full report as JSON")
    parser.add_argument("--only", type=int, help="compile only this block number")
    parser.add_argument("--keep", action="store_true", help="keep the temporary directory")
    args = parser.parse_args()

    if not args.notebook.is_file():
        print(f"error: notebook not found: {args.notebook}", file=sys.stderr)
        return 2
    if shutil.which(args.gxx) is None:
        print(f"error: compiler not found: {args.gxx}", file=sys.stderr)
        return 2

    all_blocks = parse_blocks(args.notebook)
    blocks = [b for b in all_blocks if b.number == args.only] if args.only else all_blocks
    if not blocks:
        print(f"error: block {args.only} not found", file=sys.stderr)
        return 2

    common = common_context(all_blocks) if args.context == "common" else ""
    temp_dir = Path(tempfile.mkdtemp(prefix="dndl_snippets_"))
    results: list[dict] = []
    try:
        def source_for(block: Block) -> str:
            if common and block.number != 1:
                return common + "\n\n" + block.code + "\n"
            return block.code + "\n"

        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            futures = [pool.submit(compile_one, b, source_for(b), temp_dir, args.gxx, args.timeout) for b in blocks]
            for f in concurrent.futures.as_completed(futures):
                results.append(f.result())
        results.sort(key=lambda r: r["number"])

        passed = sum(1 for r in results if r["ok"])
        failed = len(results) - passed
        print(f"{args.notebook.name}: {len(results)} C++ blocks")
        print(f"context: {'common typedef block prepended' if common else 'block text only'}")
        print(f"compiler: {args.gxx} -std=c++17 -O2 -Wall -Wextra -Wpedantic")
        print(f"PASS {passed}  FAIL {failed}")
        for r in results:
            if not r["ok"]:
                print(f"FAIL #{r['number']:03d} lines {r['start_line']}-{r['end_line']} {r['heading']}")
                print(f"  {r['first_error'] or 'compiler failed without an error line'}")

        if args.json:
            report = {
                "notebook": str(args.notebook),
                "context": args.context,
                "compiler": args.gxx,
                "command": f"{args.gxx} -std=c++17 -O2 -Wall -Wextra -Wpedantic -c <block>.cpp",
                "total": len(results),
                "passed": passed,
                "failed": failed,
                "blocks": results,
            }
            args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"report: {args.json}")
        return 0 if failed == 0 else 1
    finally:
        if args.keep:
            print(f"temporary directory kept: {temp_dir}")
        else:
            shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
