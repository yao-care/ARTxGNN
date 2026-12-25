#!/usr/bin/env python3
"""藥物頁「## Ensayos Clínicos Registrados en Argentina」（在地試驗表）的薄殼（ARTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「Evidencia de Ensayos Clínicos」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、西班牙文字樣、插入位置、紀錄 id 前綴、查詢藥名對照。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文，不翻譯**。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run       # 只查、只印數字
  python3 scripts/build_local_trials.py --check         # gate 用（不連網）
  python3 scripts/build_local_trials.py --check-online  # 重查 CTG，確認索引（含「沒有試驗」的頁）仍然成立
  python3 scripts/build_local_trials.py --refresh       # 不連網，依既有紀錄重算表格文字（改字樣後用）
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Argentina"          # CTG AREA[LocationCountry] 的值
HEADING = "## Ensayos Clínicos Registrados en Argentina"
BEFORE = [r"^## Información de Mercado en Argentina\b", r"^## Consideraciones de Seguridad\b",
          r"^## Conclusión y Próximos Pasos\b", r"^## Descargo de responsabilidad\b"]

# 頁名與 title 是西班牙文、又沒有 front matter monitor_inn 的頁：指定查 CTG 用的英文 INN（2026-12-25 量測，2 頁）
ALIASES = {"flunarizina": "flunarizine", "sumatriptán": "sumatriptan"}

TEXT = {
    "country": "Argentina",
    "cols": ["Número de registro", "Título del ensayo", "Fase", "Estado", "Participantes",
             "Centros de investigación en Argentina", "Periodo"],
    "lead": ("Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov "
             "que indican {drug} como intervención y que tienen al menos un centro de investigación en {country}. "
             "Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos "
             "de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: "
             "si este medicamento tiene ensayos registrados en {country}. "
             "Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. "
             "El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación "
             "y no modifica el nivel de evidencia ni las recomendaciones de esta página."),
    "fac_sep": " · ",   # 分隔符實測見本次量測紀錄（CTG 的facility 名稱本身含「;」與「 / 」）
    "fac_more": " y {n} centro(s) más",
    "tail": ("Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). "
             "Se encontraron {total} registros; la tabla muestra {shown}, ordenados por fase y número de participantes. "
             "Consultado el {accessed}"),
    "summary": "Ensayos registrados en {country}: {n} (seleccionados de ClinicalTrials.gov por el país del centro de investigación)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在阿根廷的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("La tabla solo recoge datos del registro. El registro de un ensayo no es prueba de eficacia "
             "y no se ha modificado ningún nivel de evidencia de esta página."),
}

CFG = L.Cfg(ROOT, "ar", COUNTRY, HEADING, BEFORE, TEXT, aliases=ALIASES)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
