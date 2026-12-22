---
layout: default
title: Valsartán
parent: Solo Predicción del Modelo (L5)
nav_order: 387
evidence_level: L5
indication_count: 6
drugbank_id: DB00177
monitor_inn: "Valsartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "Prinzmetal angina"]
last_modified_at: 2026-12-22
description: "Valsartán: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Valsartán
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

## Valsartán: Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Valsartán es un antagonista del receptor de angiotensina II (ARA-II) que bloquea el sistema renina-angiotensina-aldosterona (SRAA) y se comercializa en Argentina en numerosos productos de un solo principio activo.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)**,
pero actualmente no hay ensayos clínicos registrados y la única publicación vinculada estudia otro fármaco (avosentán) en un modelo animal.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Valsartán (traducción no oficial): «La angiotensina II se forma a partir de la angiotensina I en una reacción catalizada por la enzima convertidora de angiotensina (ECA, cininasa II). La angiotensina II es el principal agente presor del sistema renina-angiotensina, con efectos que incluyen vasoconstricción, estimulación de la síntesis y liberación de aldosterona, estimulación cardíaca y reabsorción renal de sodio. […] Diovan (valsartán) bloquea los efectos vasoconstrictores y secretores de aldosterona de la angiotensina II al bloquear selectivamente la unión de la angiotensina II al receptor AT 1 en muchos tejidos, como el músculo liso vascular y la glándula suprarrenal.» Texto original en inglés: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Diovan (valsartan) blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213), versión del 2026-08-11; consultado el 2026-12-21). Según la información conocida, valsartán pertenece a la clase de los ARA-II: bloquea el receptor AT1 de la angiotensina II, reduce la presión arterial y disminuye el daño renal impulsado por el SRAA.

Mecanísticamente, es plausible que el bloqueo del SRAA beneficie a un riñón dañado por hipertensión severa, porque la angiotensina II contribuye a la vasoconstricción, la inflamación y la fibrosis renal.

Sin embargo, esta es una predicción computacional. La única publicación vinculada (PMID 24368192) estudia avosentán, un antagonista de endotelina, en ratas transgénicas; no estudia valsartán ni a pacientes. Por ello, el nivel de evidencia se fija en L5: ningún estudio citado evalúa directamente valsartán en esta enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24368192](https://pubmed.ncbi.nlm.nih.gov/24368192/) | 2014 | Preclínico (modelo animal, otro fármaco) | Pharmacological Research | Avosentán, un antagonista de endotelina, protegió contra la nefropatía hipertensiva en ratas transgénicas a dosis que no causaron retención de líquidos. No evalúa valsartán. |

## Información de Mercado en Argentina

Se listan 20 autorizaciones vigentes de valsartán como único principio activo; la lista puede ser parcial. Los datos locales no incluyen el texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 54916 | DILCORAN | 160 mg comp.rec.x 56 | Casasco | Vigente |
| 38032 | SARVAL | 80 mg comp.rec.x 15 | Baliarda | Vigente |
| 54917 | DILCORAN | 320 mg comp.rec.x 56 | Casasco | Vigente |
| 57481 | PALIAX | 320 mg comp.rec.x 30 | Gador | Vigente |
| 50883 | SEMANAR | 160 mg comp.rec.x 14 | Microsules Arg. | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje de TxGNN es muy alto (0.9997), pero no existen ensayos clínicos ni estudios que evalúen valsartán en esta enfermedad. La única publicación corresponde a otro fármaco en un modelo animal.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente valsartán (u otros ARA-II) en enfermedad renal hipertensiva maligna
- Datos del mecanismo de acción y del prospecto de ANMAT (advertencias y contraindicaciones)
- Evaluación de seguridad renal específica, en particular riesgo de hiperpotasemia y deterioro de la función renal
- Revisión de la literatura clínica existente sobre bloqueo del SRAA en hipertensión maligna

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

