# LaTeX 讲义排版规范 — Copilot Skill

## 描述
缪子探测器课程讲义的 LaTeX 排版规范。当用户在 `Latex/` 目录下编辑或新建 `.tex` 文件时，按此规范检查并修正问题。

## 文件结构
```
Latex/
├── muon-lecture.sty    # 统一风格包（所有讲义共用）
├── TEMPLATE.tex        # 新讲义模板（复制此文件开始新讲义）
├── 01_Python环境搭建与基础数据处理.tex
├── 02_...tex
└── SKILL.md            # 本文件
```

## 排版规则

### 1. 代码块必须用 lstlisting 包裹
**禁止**裸写 Python/命令行代码。所有代码必须包裹在 lstlisting 环境中：

```latex
% ✅ 正确
\begin{lstlisting}[language=Python]
import pandas as pd
df = pd.read_csv('data.txt')
df.head()
\end{lstlisting}

% ❌ 错误 — 裸写代码，_ # % 等字符会被 LaTeX 解释
import pandas as pd
df = pd.read\_csv('data.txt')
```

### 2. 代码中不需要转义特殊字符
在 lstlisting 环境内，以下字符**不需要**转义：
- `_` → 直接写 `_`，不要写 `\_`
- `#` → 直接写 `#`，不要写 `\#`
- `%` → 直接写 `%`，不要写 `\%`
- `$` → 直接写 `$`，不要写 `\$`
- `\` → 直接写 `\`，不要写 `\textbackslash{}`

### 3. 表格用 tabularx 自适应宽度
表格宽度超过页面时会溢出。使用 `tabularx` + `\textwidth` 解决：

```latex
% ✅ 正确 — 自适应页面宽度
{\small
\begin{tabularx}{\textwidth}{|c|c|X|}
\hline
\textbf{列1} & \textbf{列2} & \textbf{解决方法} \\
\hline
问题 & 原因 & 较长的内容会自动换行 \\
\hline
\end{tabularx}
}

% ❌ 错误 — 固定宽度容易溢出
\begin{tabular}{|c|c|c|}
...
\end{tabular}
```

### 4. 列表和步骤用 enumerate/itemize
课堂练习、步骤说明等不要裸写，用列表环境：

```latex
% ✅ 正确
\begin{enumerate}
\item \textbf{练习1}：描述内容
\item \textbf{练习2}：描述内容
\end{enumerate}

% ❌ 错误
练习 1：描述内容
- 补充说明
```

### 5. 新建讲义的流程
1. 复制 `TEMPLATE.tex` 为新文件名（如 `02_xxx.tex`）
2. 第一行保持 `% !TEX program = xelatex`
3. 第二行保持 `\usepackage{muon-lecture}`
4. 在 `\begin{document}` 和 `\end{document}` 之间编写内容

### 6. 可忽略的警告
以下警告不影响输出，无需修复：
- `Font shape 'TU/SimHei(0)/b/n' undefined` — 字体无粗体变体
- `xeCJK Warning: Redefining CJKfamily` — ctex 正常行为
- `Underfull \hbox (badness 10000)` — tabularx 自动换行
- `Overfull \hbox (< 25pt)` — 轻微溢出不可见

### 7. 需要修复的问题
以下问题必须修正：
- `Overfull \hbox (> 25pt)` — 代码或表格溢出，用 lstlisting/tabularx 包裹
- 裸写的 Python/命令行代码 — 移入 lstlisting 环境
- `\textbackslash{}` 出现在代码中 — 说明代码没有用 lstlisting 包裹
- `\#\%\%` 等转义序列 — 说明代码没有用 lstlisting 包裹
