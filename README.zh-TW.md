<!-- language-bar -->
<div align="center">

[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

</div>

---

# ICPC/OI 演算法模板集

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++17/20](https://img.shields.io/badge/C%2B%2B-17%2F20-00599C.svg?logo=c%2B%2B)](https://isocpp.org/)

<p align="center">
  <img src="docs/compile-gate.svg" alt="編譯校驗：筆記本、程式碼區塊解析、公共型別定義、逐塊 g++ 編譯、通過/失敗報告" width="100%">
</p>
<p align="center"><sub>243 個 C++ 程式碼區塊逐個獨立編譯；預設前置常用型別定義區塊。</sub></p>

## 關於本倉庫

這是我在競賽程式設計中積累的個人演算法模板集，涵蓋資料結構、圖論、數學、字串、動態規劃、計算幾何、網路流及進階技巧。實作參考了 KACTL、jiangly 等資料，關鍵實作附有複雜度與邊界說明，方便賽時查閱。

模板仍在完善。錯誤與改進建議請提 Issue 或 PR。

## 文件

- **[algorithm-notebook-cn.md](algorithm-notebook-cn.md)** — 完整模板集（12,835 行，243 個 C++ 程式碼區塊）
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — 貢獻指南
- **[SECURITY.md](SECURITY.md)** — 安全漏洞回報

## 特性

- **9 個章節**覆蓋競賽程式設計主要領域
- **243 個 C++ 程式碼區塊（約 9,800 行）**，參考 KACTL、jiangly 等實作
- **複雜度速查表**，多數模板附時間/空間複雜度標註
- **部分實作帶複雜度與邊界說明**
- **以模板節選為主**：標註「完整實作」的程式碼區塊可直接使用，其餘片段需依題目補全

## 快速開始

```bash
git clone https://github.com/dreamnight16/algorithm-templates.git
cd algorithm-templates

# 瀏覽模板
cat algorithm-notebook-cn.md

# 取出一個程式碼區塊，補齊 main 後單獨編譯
g++ -std=c++20 -O2 -Wall snippet.cpp -o snippet
```

## 程式碼區塊編譯檢查

倉庫內建 `tools/check_snippets.py`，將 `algorithm-notebook-cn.md` 中的 C++ 程式碼區塊逐一當作獨立翻譯單元編譯。預設會先把開頭的「常用型別定義」區塊前置到每個區塊，因此檢查的是片段在該上下文中能否編譯，而非執行時是否正確。

```bash
python tools/check_snippets.py
```

腳本呼叫 `g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -c`，需要本機有 `g++`；`--gxx` 可指定編譯器。結束碼 0 表示全部通過，1 表示有失敗，2 表示筆記本、編譯器或指定區塊缺少。`--json report.json` 輸出逐區塊報告，`--only N` 只編譯第 N 塊，`--context none` 關閉共用上下文。

目前執行結果（2026-12-20 以 g++ 16.1.0 複核）：243 個區塊中 127 個通過、116 個失敗。失敗主要是依賴前文型別或函式的片段（如 `EdgeList`、`Dinic`、`Point`）以及只展示用法的頂層敘述；倉庫不會為了通過檢查而補寫膠水程式碼。已修正的是明確的宣告與命名錯誤。

## 回饋與貢獻

發現錯誤或有改進建議？歡迎提 [Issue](https://github.com/dreamnight16/algorithm-templates/issues) 或 [Pull Request](https://github.com/dreamnight16/algorithm-templates/pulls)。

## 授權條款

MIT — 詳見 [LICENSE](LICENSE)。

## 參考

- [CP-Algorithms](https://cp-algorithms.com/)
- [OI Wiki](https://oi-wiki.org/)
- [KACTL](https://github.com/kth-competitive-programming/kactl)
