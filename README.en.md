<!-- language-bar -->
<div align="center">

[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

</div>

---

# ICPC/OI Algorithm Template Collection

**My personal competitive programming codebook — shared publicly in the hope it helps others.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++17/20](https://img.shields.io/badge/C%2B%2B-17%2F20-00599C.svg?logo=c%2B%2B)](https://isocpp.org/)

## About

This is my personal collection of algorithm templates accumulated through competitive programming practice, covering data structures, graph theory, mathematics, strings, dynamic programming, computational geometry, network flows, and advanced techniques.

It's still a work in progress — **feedback, bug reports, and pull requests are all welcome. Let's learn together.**

## Docs

- **[简体中文](README.zh-CN.md)** | **[繁體中文](README.zh-TW.md)** | **[日本語](README.ja.md)** | **[English](README.en.md)**
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — How to contribute

## Features

- **10+ chapters** covering major competitive programming domains
- **~10,000 lines** of C++ templates, referenced against KACTL and jiangly
- **Complexity cheat sheets** for every algorithm
- **Complexity and boundary notes** on the core implementations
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

## Feedback & Contributions

Found a bug or have a suggestion? Open an [Issue](../../issues) or submit a [Pull Request](../../pulls). Let's improve this together 🤝

## License

MIT — [LICENSE](LICENSE)

## References

- [CP-Algorithms](https://cp-algorithms.com/)
- [OI Wiki](https://oi-wiki.org/)
- [KACTL](https://github.com/kth-competitive-programming/kactl)
