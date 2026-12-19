<!-- language-bar -->
<div align="center">

[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

</div>

---

# ICPC/OI Algorithm Template Collection

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++17/20](https://img.shields.io/badge/C%2B%2B-17%2F20-00599C.svg?logo=c%2B%2B)](https://isocpp.org/)

<p align="center">
  <img src="docs/compile-gate.svg" alt="Compile gate: notebook, block parser, common typedef context, per-block g++ compile, pass/fail report" width="100%">
</p>
<p align="center"><sub>Each of the 243 C++ blocks is compiled on its own; the common typedef block is prepended by default.</sub></p>

## About

This is my personal collection of algorithm templates accumulated through competitive programming practice, covering data structures, graph theory, mathematics, strings, dynamic programming, computational geometry, network flows, and advanced techniques. Implementations reference KACTL and jiangly, and key implementations include complexity and boundary notes.

The collection is still being revised. Feedback, bug reports, and pull requests are welcome.

## Docs

- **[简体中文](README.zh-CN.md)** | **[繁體中文](README.zh-TW.md)** | **[日本語](README.ja.md)** | **[English](README.en.md)**
- **[algorithm-notebook-cn.md](algorithm-notebook-cn.md)** — Full template collection (12,835 lines, 243 C++ code blocks)
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — How to contribute
- **[SECURITY.md](SECURITY.md)** — Reporting security issues

## Features

- **9 chapters** covering major competitive programming domains
- **243 C++ code blocks (~9,800 lines)**, referenced against KACTL and jiangly
- **Complexity cheat sheets** with time/space notes on many templates
- **Complexity and boundary notes** on some implementations
- **Excerpt-first**: blocks marked as complete implementations are self-contained; other snippets need problem-specific glue

## Quick Start

```bash
git clone https://github.com/dreamnight16/algorithm-templates.git
cd algorithm-templates

# Browse templates
cat algorithm-notebook-cn.md

# Extract a block, add a main, then compile it
g++ -std=c++20 -O2 -Wall snippet.cpp -o snippet
```

## Code Block Compilation Check

The repository includes `tools/check_snippets.py`, which compiles each C++ block in `algorithm-notebook-cn.md` as a separate translation unit. The opening "Common Typedefs" block is prepended by default, so the check verifies whether a snippet compiles in that context, not whether it is runtime-correct.

```bash
python tools/check_snippets.py
```

The script runs `g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -c` and needs a local `g++`; `--gxx` selects another compiler. Exit code 0 means all blocks compiled, 1 means at least one failed, and 2 means the notebook, compiler, or requested block is missing. `--json report.json` writes a per-block report, `--only N` compiles a single block, and `--context none` disables the shared context.

Current result (re-checked 2026-12-20 with g++ 16.1.0): 127 of 243 blocks passed and 116 failed. The failures are mostly snippets that rely on types or functions defined earlier (`EdgeList`, `Dinic`, `Point`, ...) and top-level statements that only demonstrate usage. The repository does not add glue code just to make them pass; the fixes applied so far address unambiguous declaration and naming errors.

## Feedback & Contributions

Found a bug or have a suggestion? Open an [Issue](https://github.com/dreamnight16/algorithm-templates/issues) or submit a [Pull Request](https://github.com/dreamnight16/algorithm-templates/pulls).

## License

MIT — [LICENSE](LICENSE)

## References

- [CP-Algorithms](https://cp-algorithms.com/)
- [OI Wiki](https://oi-wiki.org/)
- [KACTL](https://github.com/kth-competitive-programming/kactl)
