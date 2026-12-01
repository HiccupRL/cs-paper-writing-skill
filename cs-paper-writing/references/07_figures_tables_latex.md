# 07 · Figures, Tables, Captions & LaTeX Hygiene (CS / CV / RL)

Reviewers frequently scan **Title → Abstract → Fig. 1 → Fig. 2 (Pipeline) → Main Table** before reading full prose. Visual clarity and LaTeX craftsmanship directly shape perceived paper rigor.

---

## 1. Figure Planning & Figure 1 Selection

Plan all figures from the Claim–Evidence Matrix (`One figure = One clear claim`):

| Venue Layout | Figure 1 Placement | Dominant Award-Paper Fig. 1 Archetype |
|---|---|---|
| **2-Column (CVPR / ICCV / ECCV / ICML)** | **Page 1** (usually full-width `figure*` teaser at top) | **Visual Showcase** (CV capability) or **Contrast Panel** (prior failure vs. ours, with zoomed insets) |
| **1-Column (NeurIPS / ICLR / CoRL)** | **Page 1 or Page 2** | **Quantitative Curve / Scaling Plot** (RL/ML) or **Conceptual Mechanism Diagram** |

- **Method Overview (Fig. 2)**: Always align visual blocks left-to-right (or top-to-bottom) in the exact order of Method subsections (`Sec. 3.1 → 3.2 → 3.3`), using the **exact same mathematical symbols** as the text.
- **RL Learning Curves**: Show smoothed curves with **shaded 95% bootstrap CI / IQM bands**, clear x-axis units (`Env Steps` / `Wall-Clock Hours`), readable font size (≥ 8–9 pt at print scale), and colorblind-safe palettes (Okabe-Ito / Viridis / Tableau; keep method colors identical across ALL figures!).
- **CV Qualitative Grids**: Equal aspect ratios, aligned crops, bold red/green zoom-in boxes, clear column headers, `Ours` placed consistently (rightmost or bottommost), and vector PDF/SVG text overlays (no blurry rasterized labels).
- **Zero Fabricated Visuals**: Never invent result curves, renders, or numbers. For missing data, place a clearly labeled `\TODO{}` / planned placeholder describing the exact figure spec.

---

## 2. Self-Contained Captions (Bold Takeaway First)

A reader must understand the key message of every figure and table **without hunting through the main text**:

1. **Sentence 1 (Bold Takeaway)**: State the main conclusion immediately in bold:
   - `\caption{\textbf{Mip-Splatting eliminates aliasing across unseen zoom scales.} ...}`
   - `\caption{\textbf{Sample efficiency on DMC-Hard (10 seeds, IQM with 95\% stratified bootstrap CIs).} ...}`
2. **Sentence 2–3 (Protocol & Legend)**: Briefly specify dataset/setting, what colors/arrows/bold/underline mean, and where the reader should look (`red insets`, `dashed baseline`).
3. **Length**: ~40–70 words for Fig. 1 / Main Table; concise 20–45 words for secondary figures.

---

## 3. Publication-Grade Tables (`booktabs` Hard Rules)

### Non-Negotiable Rules
1. **Caption Placement**: Table captions go **ABOVE** the tabular (`\caption{...}\label{tab:...}` before `\begin{tabular}`); figure captions go **BELOW** the graphic.
2. **Use `booktabs` Only**: Use `\toprule`, `\midrule`, `\bottomrule`, and `\cmidrule(lr){a-b}` for grouped headers. **Zero vertical lines (`|`)**, zero double rules (`\hline\hline`), and no `\hline` between every row.
3. **Metric Directions & Units**: Put `$\uparrow$` / `$\downarrow$` and units directly in column headers (`PSNR $\uparrow$`, `LPIPS $\downarrow$`, `FPS $\uparrow$`, `Time (ms) $\downarrow$`).
4. **Precision & Alignment**: Left-align method names (`l`); right/center-align or `siunitx`-align numbers with **identical decimal places** inside every metric column.
5. **Restrained Highlighting**: **Bold** the best result; `\underline{}` the second-best (or apply subtle light-gray shading `\rowcolor{gray!10}` only to the `Ours` row). Never turn a table into a rainbow.
6. **One Table, One Message**: Do not mix unrelated benchmarks and ablations into one sprawling table.

### Clean LaTeX Table Template
```latex
\begin{table}[t]
\centering
\caption{\textbf{Quantitative comparison on \TODO{Benchmark}.} All methods use the same \TODO{backbone/budget}. Best in \textbf{bold}, second \underline{underlined}.}
\label{tab:main}
\small
\setlength{\tabcolsep}{5pt}
\begin{tabular}{lcccc}
\toprule
Method & Metric A $\uparrow$ & Metric B $\downarrow$ & FPS $\uparrow$ & VRAM (GB) $\downarrow$ \\
\midrule
Baseline 1~\cite{key1} & \TODO{} & \TODO{} & \TODO{} & \TODO{} \\
Baseline 2~\cite{key2} & \TODO{} & \TODO{} & \TODO{} & \TODO{} \\
\midrule
\textbf{Ours} & \textbf{\TODO{}} & \textbf{\TODO{}} & \textbf{\TODO{}} & \textbf{\TODO{}} \\
\bottomrule
\end{tabular}
\end{table}
```

---

## 4. LaTeX Craftsmanship & Float Hygiene

- **Cross-References**: Use consistent macros (`\cref{sec:method}`, `\cref{fig:teaser}`, `\cref{tab:main}`, `\cref{eq:loss}` or `Sec.~\ref{...}` with non-breaking tie `~`). Verify **every** `\label` is referenced and zero `??` warnings exist in build logs.
- **Float Placement**: Prefer `[t]` (top of page) for figures and tables; avoid `[H]` unless strictly necessary; keep floats within ~1 page of their first reference; in 2-column papers, place single-column floats in the right column when possible to preserve smooth top-left reading entry.
- **No Layout Cheating**: Never shrink fonts below venue minimum, hack negative `\vspace` excessively, or alter margins/line-spread—reviewers and desk-reject scripts flag this immediately.
- **Vector Graphics**: Export plots and diagrams as vector `.pdf` (matplotlib `savefig(..., bbox_inches='tight')` with embedded TrueType fonts `pdf.fonttype = 42` so Type-3 font errors never happen).
- **Typography Hygiene**: Use non-breaking spaces before `\cite{}` (`method~\cite{foo}`), en-dashes `--` for numeric ranges (`2--4`), proper LaTeX quotes (`` ``quoted'' ``), and math-mode minus signs (`$-1.2$`).
