#!/usr/bin/env python3
"""藥物頁「## Resumen de Hechos del Listado de PAMI en Argentina」（程式產生的在地事實表）的薄殼（ARTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/ar_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 tfda.records 數出來的分布）。

本站的口徑：資料是 **PAMI 給付清單（medicamentos para entidades）**，不是 ANMAT 註冊；
「vigente」＝仍列在 PAMI 現行清單，頁面一律不寫成 ANMAT 的註冊狀態（同本站既有寫法）。

本站放哪些欄（2026-12-25 逐欄量測證據包 4,461 筆紀錄）：
  license_holder  Laboratorio（117 家，每頁相異值中位數 3）＝阿根廷藥廠名，別站不會相同
  brand_name_zh   Marca comercial（PAMI 的品名原文，每頁中位數 4）
  ingredients     Principio activo o asociación（每頁中位數 1；複方以「+」連接，看得出單方或複方）
沒有放的欄：manufacturer（4,461 筆全部與 license_holder 逐字相同）、dosage_form（PAMI 的 presentación 是
  「0.005% cr.x 30 g」這種包裝字串，每頁 7 筆就有 5 種、幾乎每筆一種，沒有分布可言）、
  license_id／source／added（識別碼與收錄註記，不是分類）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

_s = importlib.util.spec_from_file_location("ar_slt", ROOT / "scripts" / "sync_license_tables.py")
_SLT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_SLT)


def is_valid(r):
    """仍列在 PAMI 現行清單＝本站許可證表同一條規則（scripts/sync_license_tables.py _listed）"""
    return bool(_SLT._listed(r))



JUNK = {"nan", "none", "null", "n/a", "na", "-", "--"}

# PAMI 的清單把非 ASCII 字元存成「¿」「ß」（2026-12-25 量測：持證商／製造商 383 筆、品名 2 筆）。
# 持證商照本站程式許可證表既有的 LAB_FIX 寫回（scripts/sync_license_tables.py 的 _lab，例 Bag¿→Bagó、Cassarß→Cassará），
# 不然同一個藥廠在許可證表寫「Bagó」、在本表卻寫「Bag¿」。
# 品名只有一筆壞字且 LAB_FIX 沒收：KINDERVAL MAX EMULSI¿N＝EMULSIÓN（西班牙文劑型字，同一份清單其他品名都寫 EMULSION／EMULSIÓN），逐筆附依據。
BRAND_FIX = {"KINDERVAL MAX EMULSI¿N": "KINDERVAL MAX EMULSIÓN"}


def prep(records):
    """(1) 證據包裡 pandas 轉出來的佔位字串（"nan" 等）當成空值（2026-12-25 量測：本站 0 筆，規則跟其他站相同）。
    (2) 持證商／製造商的壞字照 sync_license_tables 的 LAB_FIX 寫回；品名照 BRAND_FIX（目前 1 筆）。都不改原紀錄。"""
    out = []
    for r in records or []:
        d = dict(r)
        for k, v in list(d.items()):
            if isinstance(v, str) and v.strip().lower() in JUNK:
                d[k] = ""
        for k in ("license_holder", "manufacturer"):
            if d.get(k):
                d[k] = _SLT._lab(d[k])
        if d.get("brand_name_zh") in BRAND_FIX:
            d["brand_name_zh"] = BRAND_FIX[d["brand_name_zh"]]
        out.append(d)
    return out

HEADING = "## Resumen de Hechos del Listado de PAMI en Argentina"
BEFORE = [r"^## Consideraciones de Seguridad\b", r"^## Conclusión y Próximos Pasos\b",
          r"^## Descargo de responsabilidad\b"]
FIELDS = [("license_holder", "Laboratorio", 6),
          ("brand_name_zh", "Marca comercial", 6),
          ("ingredients", "Principio activo o asociación", 4)]

TEXT = {
    "country": "Argentina",
    "cols": ["Categoría", "Valor (texto original de PAMI)", "Productos en el listado vigente"],
    "lead": ("Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este "
             "informe. Para {drug} los datos contienen {total} producto(s): {valid} en el listado vigente y "
             "{cancelled} que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado "
             "vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. "
             "Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro "
             "en ANMAT no está incluido."),
    "other": "otros {n} valor(es)",
    "names": {},
    "tail": ("Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; "
             "recuento sobre {valid} producto(s) del listado vigente en {country}. El programa recalcula la tabla "
             "cada vez que cambia el listado. Consultado el {accessed}"),
    "summary": "Resumen de hechos del listado de PAMI en {country} (recuento sobre {valid} producto(s) vigente(s))",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（阿根廷藥廠、品名、成分組合的分布，只數仍列在 PAMI 現行清單的品項），"
                "不需要新來源。口徑照本站既有寫法：PAMI 給付清單，不寫 ANMAT 註冊狀態。模型預測、證據等級與其他正文不動。"),
    "note": ("Las cifras se cuentan a partir del listado de PAMI usado en este informe y el programa las recalcula "
             "cada vez que ese listado cambia. Figurar o no en el listado de PAMI no indica el estado del registro en ANMAT."),
    "source": {"title": "PAMI — Vademécum / medicamentos para entidades",
               "url": "https://www.pami.org.ar/vademecum"},
}

CFG = L.Cfg(ROOT, "ar", HEADING, BEFORE, TEXT, FIELDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
