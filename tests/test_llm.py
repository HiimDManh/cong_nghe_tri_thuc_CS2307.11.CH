"""Kiểm thử văn mẫu lời khuyên (template)."""
import json

import pandas as pd

from src.common import path
from src.llm.faithfulness import check
from src.llm.prompt import template_advice


def test_template_whatif_zero_change_not_called_decrease() -> None:
    """Biến cố không làm đổi điểm thì văn mẫu không được nói 'giảm' (QA chấm tay 01/12)."""
    d = pd.read_csv(path("experiments/llm_faithfulness/samples_for_rating.csv"))
    f = json.loads(d.facts_json[0])
    f["what_if"] = {"A": {"diem_moi": f["diem"], "thay_doi": 0},
                    "B": {"diem_moi": f["diem"] - 70, "thay_doi": -70}}
    text = template_advice(f)
    assert f"giảm còn {f['diem']} " not in text
    assert f"giảm còn {f['diem'] - 70} " in text
    assert check(text, f)["faithful"]
