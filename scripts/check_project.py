"""Проверка комплекта GitHub без сети, GPU и повторного запуска моделей.

Запуск: python scripts/check_project.py
"""
from pathlib import Path
import ast
import csv
import io
import json
import math
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def read_csv(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

# 1. Код блокнота читается; в публичной версии нет сохранённых изображений/выводов.
notebook = json.loads((ROOT / "EcoCity_AI.ipynb").read_text(encoding="utf-8"))
assert notebook["nbformat"] == 4
for cell in notebook["cells"]:
    source = "".join(cell["source"])
    assert "data:image/" not in source and not cell.get("attachments")
    if cell["cell_type"] == "code":
        assert cell["outputs"] == [] and cell["execution_count"] is None
        python_source = "\n".join("pass" if ln.lstrip().startswith("%") else ln for ln in source.splitlines())
        ast.parse(python_source)
assert "RUN_HISTORY = False" in "\n".join("".join(c["source"]) for c in notebook["cells"])

# 2. Синтетика: 12 фото, манифест и полное совпадение сценариев с результатами.
with zipfile.ZipFile(ROOT / "data/EcoCity_AI_synthetic.zip") as archive:
    assert archive.testzip() is None
    manifest = list(csv.DictReader(io.StringIO(archive.read("synthetic/manifest.csv").decode("utf-8-sig"))))
    assert len(manifest) == 12
    filenames = [row["filename"] for row in manifest]
    assert len(set(filenames)) == 12
    assert set(archive.namelist()) == {"synthetic/manifest.csv", *("synthetic/" + name for name in filenames)}
assert filenames == [row["filename"] for row in read_csv("results/synthetic_results.csv")]
assert filenames == [row["filename"] for row in read_csv("data/synthetic_manifest.csv")]

# 3. Реальные тесты и метрики: считаем по сохранённым числам, не по инференсу.
seg = read_csv("results/segformer_real.csv")
taco = read_csv("results/grounding_dino_real.csv")
assert len(seg) == 10 and len(taco) == 12
summary = read_csv("results/segformer_comparison.csv")
for row, iou_col, mae_col in zip(summary, ["HSV IoU", "IoU"], ["HSV ошибка, п.п.", "Ошибка GVI, п.п."]):
    for value, key in [("Средний IoU", iou_col), ("MAE GVI, п.п.", mae_col)]:
        assert abs(float(row[value]) - sum(float(x[key]) for x in seg)/len(seg)) < 0.001
threshold = read_csv("results/grounding_dino_thresholds.csv")
assert [float(x["Порог"]) for x in threshold] == [0.25, 0.30, 0.40]
for row in threshold:
    tp, fp, fn = (int(row[key]) for key in ("TP", "FP", "FN"))
    assert tp + fn == 15 and int(row["Рамки"]) == tp + fp
    for key, actual in [("Precision",tp/(tp+fp)), ("Recall",tp/(tp+fn)), ("F1",2*tp/(2*tp+fp+fn))]:
        assert abs(float(row[key])-actual) <= 0.00051, (key, row)
assert [sum(int(row[key]) for row in taco) for key in ("TP","FP","FN")] == [6,27,9]

# 4. Исторический набор: только метаданные и вычисленные GVI.
history = read_csv("results/history_gvi.csv")
metadata = read_csv("data/monitoring_metadata.csv")
assert len(history) == len(metadata) == 15
assert {(r["Точка"], r["Дата"]) for r in history} == {(r["point_id"], r["date"]) for r in metadata}
by_point = {str(k): [int(r["Дата"][:4]) for r in history if r["Точка"] == str(k)] for k in (1,2,3)}
assert by_point == {"1": [2017,2020,2021,2022,2023,2024], "2": [2020,2021,2024,2025,2026], "3": [2020,2021,2022,2023]}
assert all(0 <= float(r["GVI, %"]) <= 100 for r in history)
assert not any(f.suffix.lower() in {".jpg", ".jpeg", ".webp", ".tif"} for f in ROOT.rglob("*") if f.is_file() and ".git" not in f.parts)
assert not (ROOT / "data/EcoCity_AI_history_data.zip").exists()
assert not (ROOT / "EcoCity_AI_итоговый.ipynb").exists()

# 5. Все разделы Jupyter Book и локальные изображения существуют.
toc = (ROOT / "book/_toc.yml").read_text(encoding="utf-8")
for chapter in re.findall(r"(?:root:|file:)\s*([^\s]+)", toc):
    assert (ROOT / "book" / (chapter + ".md")).is_file(), chapter
for md in [ROOT/"README.md",*sorted((ROOT/"book").glob("*.md"))]:
    for target in re.findall(r"!\[[^\]]*\]\(([^)]+)\)",md.read_text(encoding="utf-8")):
        if not target.startswith("http"):
            assert (md.parent / target).is_file(), (md, target)
assert (ROOT / ".github/workflows/deploy.yml").is_file()
assert len(history)+len(seg)+len(taco)+len(manifest) == 49
print("OK — notebook syntax, synthetic archive, 49 observations, saved metrics, book chapters and graphics.")
print("The check does not perform ML inference or deploy GitHub Pages.")
