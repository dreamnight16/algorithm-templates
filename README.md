<!-- language-bar -->
<div align="center">

[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

</div>

---

# ICPC/OI Algorithm Template Collection

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++17/20](https://img.shields.io/badge/C%2B%2B-17%2F20-00599C.svg?logo=c%2B%2B)](https://isocpp.org/)

<p align="center">
  <img src="docs/compile-gate.svg" alt="编译校验：笔记本、代码块解析、公共类型定义、逐块 g++ 编译、通过/失败报告" width="100%">
</p>
<p align="center"><sub>243 个 C++ 代码块逐个独立编译；默认前置常用类型定义块。</sub></p>

## 关于本仓库

这是我在竞赛编程中积累的个人算法模板集，涵盖数据结构、图论、数学、字符串、动态规划、计算几何、网络流及高级技巧。实现参考了 KACTL、jiangly 等资料，关键实现附有复杂度与边界说明。

模板仍在完善。错误与改进建议请提 Issue 或 PR。

## 文档

- **[简体中文](README.zh-CN.md)** | **[繁體中文](README.zh-TW.md)** | **[日本語](README.ja.md)** | **[English](README.en.md)**
- **[algorithm-notebook-cn.md](algorithm-notebook-cn.md)** — 完整模板集（12,835 行，243 个 C++ 代码块）
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — 如何参与贡献
- **[SECURITY.md](SECURITY.md)** — 安全漏洞报告

## 特性

- **9 个章节**覆盖竞赛编程主要领域
- **243 个 C++ 代码块（约 9,800 行）**，参考 KACTL、jiangly 等实现
- **复杂度速查表**，多数模板附时间/空间复杂度标注
- **部分实现带复杂度与边界说明**
- **模板节选为主**：标注“完整实现”的代码块可直接使用，其余片段需按题面补全

## 快速开始

```bash
git clone https://github.com/dreamnight16/algorithm-templates.git
cd algorithm-templates

# 浏览模板
cat algorithm-notebook-cn.md

# 摘出一个代码块，补全 main 后单独编译
g++ -std=c++20 -O2 -Wall snippet.cpp -o snippet
```

## 代码块编译校验

仓库自带 `tools/check_snippets.py`，把 `algorithm-notebook-cn.md` 里的 C++ 代码块逐个当作独立翻译单元编译。默认会先把开头的“常用类型定义”块前置到每个块，因此校验的是片段在该上下文下能否编译，不是运行时是否正确。

```bash
python tools/check_snippets.py
```

脚本调用 `g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -c`，需要本机有 `g++`；`--gxx` 可指定编译器。退出码 0 表示全部通过，1 表示有失败，2 表示笔记本、编译器或指定代码块缺失。`--json report.json` 输出逐块报告，`--only N` 只编译第 N 块，`--context none` 关闭公共上下文。

当前运行结果（2026-12-20 用 g++ 16.1.0 复核）：243 个代码块中 127 个通过、116 个失败。失败主要是依赖前文类型或函数的片段（如 `EdgeList`、`Dinic`、`Point`）和只展示用法的顶层语句；仓库不会为了通过校验而补写胶水代码。已修正的是明确的声明和命名错误。

## 反馈与贡献

错误与改进建议请提 [Issue](https://github.com/dreamnight16/algorithm-templates/issues) 或 [Pull Request](https://github.com/dreamnight16/algorithm-templates/pulls)。

## 许可证

MIT — [LICENSE](LICENSE)

## 参考

- [CP-Algorithms](https://cp-algorithms.com/)
- [OI Wiki](https://oi-wiki.org/)
- [KACTL](https://github.com/kth-competitive-programming/kactl)
