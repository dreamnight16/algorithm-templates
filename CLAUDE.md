# CLAUDE.md

> ICPC/OI Algorithm Template Collection — competitive programming reference in C++17/20.

## Project overview

A single comprehensive Markdown file (`algorithm-notebook-cn.md`, 12,835 lines, 243 fenced C++ blocks) containing competitive programming implementations. Many blocks are excerpts that rely on definitions from earlier blocks; the common typedef block is shared context, not a guarantee that every block is standalone.

## Tech stack

- **Language**: C++17/20 (GCC 9+, Clang 10+, MSVC 2019+)
- **Build**: No build system — `tools/check_snippets.py` compiles blocks as separate translation units, prepending the common typedef block
- **Format**: Markdown with fenced C++ code blocks

## File structure

```
.
├── README.md / README.en.md / README.zh-CN.md / README.zh-TW.md / README.ja.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── .gitignore
├── CLAUDE.md
├── tools/check_snippets.py      # Block-level compile check
└── algorithm-notebook-cn.md     # Main template collection
```

## Code conventions

- **Bilingual comments**: Chinese explanations with English algorithm names
- **Excerpt-first blocks**: Complete implementations compile standalone; other snippets assume earlier definitions and use the common typedef block as context
- **Complexity annotations**: `// O(N log N)` or equivalent on every entry
- **Modern C++**: `auto`, structured bindings, `std::optional`, `using ll = long long`
- **Named constants**: `INF`, `LINF`, `MOD` instead of magic numbers
- **Fast I/O**: `ios::sync_with_stdio(false); cin.tie(nullptr)` in main templates
- **References**: KACTL and jiangly style patterns for core data structures

## Adding new algorithms

1. Place in the appropriate section of `algorithm-notebook-cn.md`
2. Follow the existing template format: `### Name (中文名)` → code block
3. Include time/space complexity
4. Ensure the code compiles with `g++ -std=c++17 -O2 -Wall`
5. Update the Table of Contents

## Common commands

```bash
# Compile every fenced C++ block (common typedef block prepended)
python tools/check_snippets.py

# Compile one block only
python tools/check_snippets.py --only 43

# Strip leading numbers for extraction
sed 's/^[0-9]\+\t//' algorithm-notebook-cn.md > stripped.md
```
