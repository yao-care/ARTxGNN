---
layout: default
title: Fosfomicina
parent: Solo Predicción del Modelo (L5)
nav_order: 190
evidence_level: L5
indication_count: 8
drugbank_id: DB00828
monitor_inn: "Fosfomycin"
predicted_indications: ["uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "epiglottitis", "urogenital tuberculosis", "laryngitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "pyelitis"]
last_modified_at: 2026-11-24
description: "Fosfomicina: nueva indicación predicha, Enfermedad inflamatoria uterina (uterine inflammatory disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 3 (en el listado vigente: 3)"
---

# Fosfomicina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Fosfomicina: Enfermedad inflamatoria uterina (uterine inflammatory disease)
{: .text-alpha }

## Resumen en Una Frase

Fosfomicina es un antibiótico bactericida que se comercializa actualmente en Argentina. El modelo TxGNN predice que podría ser útil para la **enfermedad inflamatoria uterina (uterine inflammatory disease)**. Los datos compilados incluyen **2 ensayos clínicos** y **1 publicación**, pero ninguno estudia directamente esta enfermedad, por lo que la evidencia es muy débil.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad inflamatoria uterina (uterine inflammatory disease) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (3 de 3) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fosfomicina (traducción no oficial): «CONTEPO es un fármaco antibacteriano. […] La fosfomicina es un fármaco antibacteriano epóxido que altera la síntesis de la pared celular bacteriana al unirse covalentemente a la fosfoenolpiruvato transferasa (MurA) e inhibirla, con lo que bloquea la síntesis de peptidoglucano. La fosfomicina es bactericida frente a Enterobacterales.» Texto original en inglés: "CONTEPO is an antibacterial drug. […] Fosfomycin is an epoxide antibacterial drug that disrupts bacterial cell wall synthesis by covalently binding and inhibiting phosphoenolpyruvate transferase (MurA), thereby blocking the synthesis of peptidoglycan. Fosfomycin is bactericidal against Enterobacterales." ([DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94), versión del 2025-11-04; consultado el 2026-11-19). Según la farmacología conocida, la fosfomicina inhibe la enzima MurA y bloquea el primer paso de la síntesis del peptidoglicano bacteriano. Tiene actividad amplia contra bacterias Gram negativas y algunas Gram positivas.

La inflamación del útero puede tener origen infeccioso bacteriano. Por eso es plausible, en teoría, que un antibiótico de amplio espectro tenga algún papel. Sin embargo, esta relación es solo una hipótesis. Los estudios vinculados no abordan la enfermedad uterina ni evalúan la fosfomicina para tratarla.

La predicción debe tomarse como una señal del modelo y no como una indicación respaldada por la clínica. No hay estudios que demuestren eficacia, dosis, vía de administración ni seguridad de la fosfomicina en esta enfermedad.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Reclutando | 5000 | Estudio general de farmacocinética y seguridad de fármacos poco estudiados en niños y adultos jóvenes. No es específico de enfermedad uterina. |
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completado | 3520 | Estudio farmacocinético pediátrico de fármacos usados según la práctica habitual. No tiene relación con enfermedad uterina; solo sirve como información de fondo sobre dosificación y seguridad. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35653789](https://pubmed.ncbi.nlm.nih.gov/35653789/) | 2022 | Cohorte prospectiva controlada | Journal of Obstetrics and Gynaecology | Estudio sobre cistitis asociada a dienogest en mujeres con endometriosis. No evalúa la fosfomicina para tratar inflamación uterina. |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 49334 | SOLUFOS | 500 mg caps.x 24 | Gobbi | Vigente |
| 49333 | SOLUFOS | 500 mg caps.x 12 | Gobbi | Vigente |
| 46123 | FOSFOMICINA LUAR | 1 g IV iny.f.a.caja x 10 | Química Luar | Vigente |

La tabla muestra los 3 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de principio activo único; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. El texto de indicación aprobada no figura en los datos locales.

<!-- review:begin ar-lic-20261201s-fosfomicina-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las tres autorizaciones están vigentes y corresponden a productos de principio activo único.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-fosfomicina-1 -->

<!-- review:begin ar-lf-20261225-fosfomicina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fosfomicina los datos contienen 3 producto(s): 3 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Gobbi | 2 |
| Laboratorio | Química Luar | 1 |
| Marca comercial | SOLUFOS | 2 |
| Marca comercial | FOSFOMICINA LUAR | 1 |
| Principio activo o asociación | fosfomicina | 3 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 3 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fosfomicina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- El puntaje del modelo es alto (0,9998), pero ningún ensayo ni publicación estudia la fosfomicina en enfermedad inflamatoria uterina. Por eso el nivel de evidencia es L5.
- Los dos ensayos son estudios farmacocinéticos generales, y el único artículo trata un tema distinto.

**Para avanzar se necesita:**
- Revisión bibliográfica dirigida a la fosfomicina en infecciones ginecológicas y uterinas (por ejemplo, endometritis).
- Datos del mecanismo de acción y de la penetración tisular de la fosfomicina en el tejido uterino.
- Estudios clínicos o de cohortes que evalúen directamente la eficacia y la seguridad en esta enfermedad.
- Información de seguridad del prospecto aprobado en Argentina, incluidas advertencias y contraindicaciones.
- Definir la vía de administración y la formulación adecuadas para un posible uso.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94) |
| 2026-12-01 | «las tres vigentes» → principio activo único; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 3 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

