<!-- language-bar -->
<div align="center">

[English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

</div>

---

# ICPC/OI 演算法模板集

**我個人的競賽程式設計板子，公開出來希望能幫到大家。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![C++17/20](https://img.shields.io/badge/C%2B%2B-17%2F20-00599C.svg?logo=c%2B%2B)](https://isocpp.org/)

## 關於本倉庫

這是我在競賽程式設計中積累的個人演算法模板集，涵蓋資料結構、圖論、數學、字串、動態規劃、計算幾何、網路流及進階技巧。所有實作參考了 KACTL、jiangly 等競賽標竿，關鍵實作附有複雜度與邊界說明，方便自己賽時使用，也希望能對各位有所幫助。

板子還在不斷完善中，**歡迎大家指出錯誤、提 Issue 或 PR，共同學習進步。**

## 文件

- **[algorithm-notebook-cn.md](algorithm-notebook-cn.md)** — 完整模板集（~10,700 行）
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — 貢獻指南
- **[SECURITY.md](SECURITY.md)** — 安全漏洞回報

## 特性

- **10+ 章節**覆蓋競賽程式設計主要領域
- **~10,000 行** C++ 模板，參考 KACTL、jiangly 等競賽標竿
- **複雜度速查表**，每個演算法標註時間/空間複雜度
- **關鍵實作帶複雜度與邊界說明**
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

## 回饋與貢獻

發現錯誤或有改進建議？歡迎提 [Issue](../../issues) 或直接發 [Pull Request](../../pulls)。大家一起完善這個板子 🤝

## 授權條款

MIT — 詳見 [LICENSE](LICENSE)。

## 參考

- [CP-Algorithms](https://cp-algorithms.com/)
- [OI Wiki](https://oi-wiki.org/)
- [KACTL](https://github.com/kth-competitive-programming/kactl)
