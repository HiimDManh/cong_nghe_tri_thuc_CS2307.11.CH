"""Tổng hợp chấm tay lời khuyên LLM của nhóm (rubric 1–5: đúng dữ kiện, dễ hiểu, hữu ích).

    python -m src.cli rating

Đọc các file chấm trong `configs/llm.yaml` (mục `rating`), gộp với kết quả kiểm tra tự động
(`experiments/llm_faithfulness/results.csv`) -> experiments/llm_rating/:
- `ratings_long.csv`: mọi dòng đã chấm + cờ chất lượng.
- `results.csv`: điểm TB mỗi nguồn (mỗi (hồ sơ, nguồn) lấy TB các người chấm trước, rồi TB theo nguồn).
- `agreement.csv`: Krippendorff α (khoảng) + độ lệch giữa từng cặp người chấm trên hồ sơ chung.
- `rater_qa.csv`: kiểm tra chất lượng từng người chấm (điền đồng loạt, mâu thuẫn rubric với kiểm tra tự động).
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd

from src.common import load_config, path, utf8_stdout

CRIT = ["dung_du_kien_1_5", "de_hieu_1_5", "huu_ich_1_5"]
OUT = path("experiments", "llm_rating")


def load_ratings(files: list[str]) -> pd.DataFrame:
    """Gộp các file chấm, chỉ giữ dòng có đủ 3 điểm; bỏ trùng (hồ sơ, nguồn, người chấm)."""
    parts = []
    for f in files:
        d = pd.read_csv(path(*f.split("/")), encoding="utf-8")
        d = d.dropna(subset=CRIT)
        d["file"] = f
        parts.append(d)
    d = pd.concat(parts, ignore_index=True)
    d["nguoi_cham"] = d["nguoi_cham"].astype(str).str.strip()
    d[CRIT] = d[CRIT].astype(float)
    return d.drop_duplicates(["profile", "provider", "nguoi_cham"], keep="first").reset_index(drop=True)


def flag_constant_blocks(d: pd.DataFrame, shared: list[int], min_block: int) -> pd.Series:
    """True cho dòng thuộc khối hồ sơ riêng mà người chấm cho điểm không đổi ở mọi nguồn và mọi tiêu chí."""
    flag = pd.Series(False, index=d.index)
    priv = d[~d["profile"].isin(shared)]
    for r, g in priv.groupby("nguoi_cham"):
        if g["profile"].nunique() >= min_block and (g.groupby("provider")[CRIT].nunique() == 1).all().all():
            flag[g.index] = True
    return flag


def krippendorff_interval(items: list[list[float]]) -> float:
    """Krippendorff α thang khoảng; `items` = danh sách điểm của các người chấm cho từng mục (bỏ mục < 2 điểm)."""
    units = [np.asarray(v, float) for v in items if len(v) >= 2]
    vals = np.concatenate(units) if units else np.array([])
    n = len(vals)
    if n < 2:
        return float("nan")
    d_o = sum(((u[:, None] - u[None, :]) ** 2).sum() / (len(u) - 1) for u in units) / n
    d_e = ((vals[:, None] - vals[None, :]) ** 2).sum() / (n * (n - 1))
    return float("nan") if d_e == 0 else float(1 - d_o / d_e)


def agreement(d: pd.DataFrame, shared: list[int]) -> pd.DataFrame:
    s = d[d["profile"].isin(shared)]
    rows = []
    for c in CRIT:
        items = s.groupby(["profile", "provider"])[c].apply(list).tolist()
        rows.append({"cap": "tất cả", "tieu_chi": c, "n_muc": len(items), "alpha": krippendorff_interval(items)})
        wide = s.pivot_table(index=["profile", "provider"], columns="nguoi_cham", values=c)
        for a, b in combinations(wide.columns, 2):
            w = wide[[a, b]].dropna()
            diff = (w[a] - w[b]).abs()
            rows.append({"cap": f"{a}–{b}", "tieu_chi": c, "n_muc": len(w),
                         "alpha": krippendorff_interval(w.values.tolist()),
                         "lech_tb": diff.mean(), "trung_khop": (diff == 0).mean(), "lech_le_1": (diff <= 1).mean()})
    return pd.DataFrame(rows)


def rater_qa(d: pd.DataFrame) -> pd.DataFrame:
    """Mỗi người chấm: số dòng, số dòng bị cờ, và số lần cho 'đúng dữ kiện' ≥ 4 khi bộ tự động thấy số ngoài dữ kiện
    (rubric: có số không có trong dữ kiện -> 1 điểm)."""
    rows = []
    for r, g in d.groupby("nguoi_cham"):
        bad = g[g["number_precision"] < 1]
        rows.append({"nguoi_cham": r, "n_dong": len(g), "n_ho_so": g["profile"].nunique(),
                     "n_dong_bi_co": int(g["co_dien_dong_loat"].sum()),
                     "n_co_ghi_chu": int(g["ghi_chu"].notna().sum()),
                     "n_auto_so_ngoai_du_kien": len(bad),
                     "n_cham_dung_ge4_khi_auto_bao_so_ngoai": int((bad["dung_du_kien_1_5"] >= 4).sum()),
                     "dung_tb_khi_auto_bao_so_ngoai": bad["dung_du_kien_1_5"].mean() if len(bad) else np.nan})
    return pd.DataFrame(rows)


def summarize(d: pd.DataFrame) -> pd.DataFrame:
    """Điểm TB theo nguồn trên các dòng không bị cờ (TB theo mục trước để hồ sơ chung không bị tính 3 lần)."""
    ok = d[~d["co_dien_dong_loat"]]
    item = ok.groupby(["provider", "profile"]).agg(**{c: (c, "mean") for c in CRIT},
                                                   faithful=("faithful", "first")).reset_index()
    g = item.groupby("provider").agg(n_ho_so=("profile", "nunique"), **{c: (c, "mean") for c in CRIT})
    g["n_dong_cham"] = ok.groupby("provider").size()
    g["n_nguoi_cham"] = ok.groupby("provider")["nguoi_cham"].nunique()
    # người chấm có đồng ý với bộ kiểm tra tự động không: 'đúng dữ kiện' TB theo nhãn faithful
    by_f = item.groupby(["provider", "faithful"])["dung_du_kien_1_5"].mean().unstack()
    g["dung_khi_auto_dat"] = by_f.get(True)
    g["dung_khi_auto_khong_dat"] = by_f.get(False)
    return g.reset_index()


def main() -> None:
    utf8_stdout()
    cfg = load_config("llm")["rating"]
    shared = list(cfg["shared_profiles"])
    d = load_ratings(cfg["files"])
    auto = pd.read_csv(path("experiments", "llm_faithfulness", "results.csv"))
    d = d.merge(auto[["profile", "provider", "faithful", "number_precision", "unsupported_numbers"]],
                on=["profile", "provider"], how="left")
    d["faithful"] = d["faithful"].astype(bool)
    d["co_dien_dong_loat"] = flag_constant_blocks(d, shared, cfg["flag_min_block"])
    OUT.mkdir(parents=True, exist_ok=True)
    d.drop(columns=["facts_json", "loi_khuyen"]).to_csv(OUT / "ratings_long.csv", index=False)
    res, agr, qa = summarize(d), agreement(d, shared), rater_qa(d)
    res.to_csv(OUT / "results.csv", index=False)
    agr.to_csv(OUT / "agreement.csv", index=False)
    qa.to_csv(OUT / "rater_qa.csv", index=False)
    print(f"[rating] {len(d)} dòng chấm, {d['nguoi_cham'].nunique()} người, {int(d['co_dien_dong_loat'].sum())} dòng "
          f"bị cờ điền đồng loạt -> {OUT}")
    print(res.round(2).to_string(index=False))
    print(qa.round(2).to_string(index=False))
    print(agr[agr["cap"] == "tất cả"].round(3).to_string(index=False))
