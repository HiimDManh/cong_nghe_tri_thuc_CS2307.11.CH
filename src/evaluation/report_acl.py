"""Bản báo cáo RÚT GỌN theo template ACL: reports/chapters/acl_abstract.md + acl_body.md -> reports/acl/ (main.tex + acl.sty + hình), biên dịch XeLaTeX.

Cần `pip install -r requirements-report.txt` (pypandoc_binary, kèm pandoc). Không sinh số mới: chỉ đổi định dạng
report.md (đã ghép từ chương + bảng do script sinh) và tóm tắt `reports/chapters/acl_abstract.md`.

    python -m src.cli report_acl      # rồi tải cả thư mục reports/acl/ lên Overleaf (Compiler: XeLaTeX)
"""
from __future__ import annotations

import json
import re
import shutil

from src.common import path, utf8_stdout
from src.evaluation.report import render

ACL = path("reports", "acl")

PREAMBLE = r"""% !TEX program = xelatex
% SINH TỰ ĐỘNG bởi `python -m src.cli report_acl` từ reports/chapters/acl_*.md – KHÔNG sửa tay.
% Overleaf: Menu -> Compiler = XeLaTeX. Template: https://github.com/acl-org/acl-style-files
\documentclass[11pt]{article}
\usepackage[final]{acl}
\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}
\setsansfont{TeX Gyre Heros}
\setmonofont[Scale=0.85]{DejaVu Sans Mono}
\usepackage{polyglossia}
\setdefaultlanguage{vietnamese}
\usepackage{microtype}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{adjustbox}
\usepackage{amsmath,amssymb}
\usepackage{fancyvrb}
\usepackage{newunicodechar}
\newunicodechar{λ}{\ensuremath{\lambda}}
\newunicodechar{Δ}{\ensuremath{\Delta}}
\newunicodechar{α}{\ensuremath{\alpha}}
\newunicodechar{π}{\ensuremath{\pi}}
\newunicodechar{ρ}{\ensuremath{\rho}}
\newunicodechar{θ}{\ensuremath{\theta}}
\newunicodechar{Σ}{\ensuremath{\Sigma}}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{↑}{\ensuremath{\uparrow}}
\newunicodechar{↓}{\ensuremath{\downarrow}}
\newunicodechar{≈}{\ensuremath{\approx}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{±}{\ensuremath{\pm}}
\newunicodechar{−}{\ensuremath{-}}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
\usepackage{hyperref}
\usepackage{xurl}
\hypersetup{colorlinks=true,linkcolor=black,urlcolor=blue!60!black,citecolor=black}
\setlength{\emergencystretch}{3em}

\title{Dự báo khả năng tài chính cá nhân theo ngành nghề bằng Mạng Bayes:\\
suy luận xuôi, suy luận ngược và so sánh với mô hình hộp đen}
\author{Mạnh \and Nam \and Khôi \and Phúc \\
  Trường Đại học Công nghệ Thông tin – ĐHQG TP.HCM \\
  Chuyên đề Công nghệ tri thức – Project 6 \\
  Mã nguồn: \url{https://github.com/HiimDManh/cong_nghe_tri_thuc_CS2307.11.CH} \\
  Demo: \url{https://congnghetrithuccs230711ch-qqbq3en2jbwbtqmn8q54nj.streamlit.app/}}

\begin{document}
\maketitle
"""

# Ký tự không có trong phông chữ -> chữ thường (biểu tượng trạng thái trong bảng/lời khuyên).
CHAR_MAP = {"✅": "(đạt)", "⚠️": "(!)", "⚠": "(!)", "\ufe0f": "", "⟦": "[[", "⟧": "]]"}


def _md_body(md: str) -> str:
    """Bỏ phần đầu (tiêu đề, mục lục) và số thứ tự trong tiêu đề (LaTeX tự đánh số)."""
    md = re.sub(r"<!--.*?-->\n?", "", md, flags=re.S)
    md = md[md.index("## 1. "):]
    md = re.sub(r"^(#{2,4}) \d+(\.\d+)*\.? ", r"\1 ", md, flags=re.M)
    md = re.sub(r"^\*Hình: .*\*$\n?", "", md, flags=re.M)  # chú thích đã có trong alt của ảnh
    for a, b in CHAR_MAP.items():
        md = md.replace(a, b)
    return md


def _tables(tex: str) -> str:
    """longtable (không chạy được ở 2 cột) -> table* co theo bề rộng trang; tiêu đề 'Bảng …' đứng ngay trước -> caption."""
    # đoạn "**Bảng N: …** chú thích" ngay trước bảng -> caption; bỏ wrapper {\def\LTcaptype{none} … } của pandoc
    pat = re.compile(r"(?:(\\textbf\{Bảng[^\n]*)\n\s*\n)?(\{\\def\\LTcaptype\{none\}[^\n]*\n)?"
                     r"\\begin\{longtable\}\[\]\{@\{\}(.*?)@\{\}\}(.*?)\\end\{longtable\}(?(2)\s*\n\})", re.S)

    def sub(m: re.Match) -> str:
        cap, cols, body = m.group(1), m.group(3), m.group(4)
        body = re.sub(r"\\toprule\\noalign\{\}", r"\\toprule", body)
        body = re.sub(r"\\(midrule|bottomrule)\\noalign\{\}", r"\\\1", body)
        body = re.sub(r"\\end(first)?head\s*|\\end(last)?foot\s*", "", body)
        # pandoc lặp lại phần đầu bảng cho trang sau: giữ lần đầu
        body = re.sub(r"(\\toprule.*?\\midrule)\s*\\toprule.*?\\midrule", r"\1", body, flags=re.S)
        body = re.sub(r"\s*\\bottomrule\s*", "\n", body).rstrip() + "\n\\bottomrule\n"
        caption = f"\\caption*{{{cap}}}\n" if cap else ""
        aligns = re.findall(r"[lrc]", cols)
        rows = [r.split(" & ") for r in re.split(r"\\\\\s*\n", body) if " & " in r]
        maxlen = [max((len(r[i].strip()) for r in rows if i < len(r)), default=1) for i in range(len(aligns))]
        textual = max(maxlen) > 45  # bảng chữ: cột p{} xuống dòng thay vì thu nhỏ
        wide = textual or len(aligns) > 3
        env, width = ("table*", "\\textwidth") if wide else ("table", "\\columnwidth")
        if textual:
            w = [min(m, 60) + 6 for m in maxlen]
            cols = "".join(f"p{{{0.96 * x / sum(w):.3f}{width}}}" for x in w)
            inner = f"\\begin{{tabular}}{{@{{}}{cols}@{{}}}}{body}\\end{{tabular}}"
        else:
            inner = (f"\\begin{{adjustbox}}{{max width={width}}}\n"
                     f"\\begin{{tabular}}{{@{{}}{cols}@{{}}}}{body}\\end{{tabular}}\n\\end{{adjustbox}}")
        return f"\\begin{{{env}}}[!htbp]\n\\centering\\small\n{caption}{inner}\n\\end{{{env}}}"

    return pat.sub(sub, tex)


def _figures(tex: str) -> str:
    tex = re.sub(r"\\pandocbounded\{\\includegraphics\[[^\]]*\]\{([^}]*)\}\}",
                 r"\\includegraphics[width=\\linewidth]{\1}", tex)
    tex = re.sub(r"\\includegraphics\[[^\]]*\]\{", r"\\includegraphics[width=\\linewidth]{", tex)
    tex = re.sub(r"\\begin\{figure\}(?!\[)", r"\\begin{figure}[!htbp]", tex)
    # Sơ đồ ASCII (verbatim) rộng hơn 1 cột -> hình toàn trang, chữ 7pt (dòng ≤ ~125 ký tự vừa \textwidth)
    return re.sub(r"\\begin\{verbatim\}(.*?)\\end\{verbatim\}",
                  lambda m: ("\\begin{figure*}[!htbp]\n\\centering\n\\begin{minipage}{\\textwidth}\n"
                             "\\fontsize{7}{8.5}\\selectfont\n\\begin{verbatim}" + m.group(1) +
                             "\\end{verbatim}\n\\end{minipage}\n\\end{figure*}"
                             if max(map(len, m.group(1).splitlines()), default=0) > 45 else m.group(0)),
                  tex, flags=re.S)


def build() -> None:
    import pypandoc  # noqa: PLC0415 – phụ thuộc tùy chọn

    utf8_stdout()
    key = json.loads(path("reports", "results", "key_numbers.json").read_text(encoding="utf-8"))
    missing: list[str] = []
    abstract = render(path("reports", "chapters", "acl_abstract.md").read_text(encoding="utf-8"), key, missing)
    # Bản rút gọn ~8 trang (acl_body.md); bản đầy đủ vẫn là reports/report.md
    md = _md_body(render(path("reports", "chapters", "acl_body.md").read_text(encoding="utf-8"), key, missing))
    # [@key] -> \citep{key} (natbib, acl_natbib.bst, reports/acl/references.bib)
    args = ["--columns=10000", "--shift-heading-level-by=-1", "--wrap=preserve", "--natbib"]
    conv = lambda s: pypandoc.convert_text(s, "latex", format="markdown-auto_identifiers", extra_args=args).replace("\r\n", "\n")  # noqa: E731
    body = _figures(_tables(conv(md)))
    # ACL: Limitations / Ethics là mục không đánh số
    body = re.sub(r"\\section\{(Limitations|Ethics Statement)\}", r"\\section*{\1}", body)
    abs_tex = conv(abstract)
    for a, b in CHAR_MAP.items():
        abs_tex = abs_tex.replace(a, b)
    bib = "\\bibliography{references}\n\\bibliographystyle{acl_natbib}\n"
    tex = PREAMBLE + "\\begin{abstract}\n" + abs_tex + "\\end{abstract}\n\n" + body + "\n" + bib + "\n\\end{document}\n"
    keys = set(re.findall(r"@\w+\{([^,]+),", (ACL / "references.bib").read_text(encoding="utf-8")))
    cited = {k.strip() for c in re.findall(r"\\cite[pt]?\{([^}]*)\}", tex) for k in c.split(",")}
    if cited - keys:
        print(f"[report_acl] CẢNH BÁO: trích dẫn không có trong references.bib: {sorted(cited - keys)}")

    ACL.mkdir(parents=True, exist_ok=True)
    (ACL / "main.tex").write_text(tex, encoding="utf-8")
    figs = ACL / "figures"
    figs.mkdir(exist_ok=True)
    for f in set(re.findall(r"\{figures/([^}]+)\}", tex)):
        shutil.copy(path("reports", "figures", f), figs / f)
    print(f"[report_acl] -> {ACL / 'main.tex'} ({len(set(re.findall(r'{figures/([^}]+)}', tex)))} hình)")
    if missing:
        print(f"[report_acl] CẢNH BÁO: placeholder thiếu trong tóm tắt: {missing}")


def main() -> None:
    build()


if __name__ == "__main__":
    main()
