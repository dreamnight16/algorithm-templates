<!-- language-bar -->
<div align="center">

[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

</div>

---

# ICPC/OI アルゴリズムテンプレート集

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++17/20](https://img.shields.io/badge/C%2B%2B-17%2F20-00599C.svg?logo=c%2B%2B)](https://isocpp.org/)

<p align="center">
  <img src="docs/compile-gate.svg" alt="コンパイル検証：ノートブック、コードブロック解析、共通 typedef、ブロック単位の g++ コンパイル、合否レポート" width="100%">
</p>
<p align="center"><sub>243 個の C++ コードブロックを個別にコンパイルし、既定では共通 typedef ブロックを先頭に付けます。</sub></p>

## 本リポジトリについて

これは競技プログラミングの練習を通じて蓄積した個人のアルゴリズムテンプレート集です。データ構造、グラフ理論、数学、文字列、動的計画法、計算幾何学、ネットワークフロー、高度なテクニックをカバーしています。実装は KACTL や jiangly などを参考にしており、主要な実装には計算量と境界条件の注記があります。

現在も見直しを続けています。バグ報告や Issue・PR は歓迎します。

## ドキュメント

- **[algorithm-notebook-cn.md](algorithm-notebook-cn.md)** — 完全なテンプレート集（12,835 行、243 個の C++ コードブロック）
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — コントリビューションガイド
- **[SECURITY.md](SECURITY.md)** — 脆弱性の報告

## 特徴

- **9 章**で競技プログラミングの主要分野をカバー
- **243 個の C++ コードブロック（約 9,800 行）**、KACTL・jiangly を参考
- **計算量チートシート**付き（多くのテンプレートに時間・空間計算量の注記）
- **一部の実装に計算量と境界条件の注記**
- **抜粋中心**：「完全実装」と明記されたブロックはそのまま使えるが、それ以外は問題ごとの補完が必要

## クイックスタート

```bash
git clone https://github.com/dreamnight16/algorithm-templates.git
cd algorithm-templates

# テンプレートを閲覧
cat algorithm-notebook-cn.md

# ブロックを抜き出し、main を補ってから単体でコンパイル
g++ -std=c++20 -O2 -Wall snippet.cpp -o snippet
```

## コードブロックのコンパイル検証

リポジトリには `tools/check_snippets.py` があり、`algorithm-notebook-cn.md` 内の C++ コードブロックをそれぞれ独立した翻訳単位としてコンパイルします。既定では冒頭の「共通型定義」ブロックを各ブロックの前に置くため、このコンテキストでコンパイルできるかを見るもので、実行時の正しさを保証するものではありません。

```bash
python tools/check_snippets.py
```

スクリプトは `g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -c` を実行するため、ローカルの `g++` が必要です（`--gxx` で別のコンパイラを指定可能）。終了コード 0 は全ブロック成功、1 は失敗あり、2 はノートブック・コンパイラ・指定ブロックが見つからないことを示します。`--json report.json` でブロックごとのレポートを出力し、`--only N` で N 番目だけを、`--context none` で共通コンテキストを無効にできます。

現在の実行結果（2026-12-20 に g++ 16.1.0 で再確認）では 243 ブロック中 127 ブロックが成功し、116 ブロックが失敗しました。失敗の多くは前方で定義された型や関数（`EdgeList`、`Dinic`、`Point` など）に依存する断片、または使い方だけを示すトップレベル文です。通すためだけの接着コードは追加せず、明確な宣言・命名の誤りだけを修正しています。

## フィードバックと貢献

バグを見つけたり改善案があれば、[Issue](https://github.com/dreamnight16/algorithm-templates/issues) または [Pull Request](https://github.com/dreamnight16/algorithm-templates/pulls) をお寄せください。

## ライセンス

MIT — [LICENSE](LICENSE) を参照。

## 参考

- [CP-Algorithms](https://cp-algorithms.com/)
- [OI Wiki](https://oi-wiki.org/)
- [KACTL](https://github.com/kth-competitive-programming/kactl)
