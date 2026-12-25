---
layout: default
title: Fluconazol
parent: Solo Predicción del Modelo (L5)
nav_order: 179
evidence_level: L5
indication_count: 1
drugbank_id: DB00196
monitor_inn: "Fluconazole"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-11-24
description: "Fluconazol: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Fluconazol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Fluconazol: queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Fluconazol es un antifúngico de tipo azol. El modelo TxGNN predice que podría ser útil para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**, pero actualmente no hay ensayos clínicos ni publicaciones que respalden esta dirección; el único sustento es el puntaje del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9924 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluconazol (traducción no oficial): «El fluconazol es un inhibidor altamente selectivo de la enzima fúngica dependiente del citocromo P450 lanosterol 14-α-desmetilasa. Esta enzima tiene la función de convertir el lanosterol en ergosterol. La consiguiente pérdida de esteroles normales se correlaciona con la acumulación de 14-α-metilesteroles en los hongos y puede ser responsable de la actividad fungistática del fluconazol.» Texto original en inglés: "Fluconazole is a highly selective inhibitor of fungal cytochrome P450 dependent enzyme lanosterol 14-α-demethylase. This enzyme functions to convert lanosterol to ergosterol. The subsequent loss of normal sterols correlates with the accumulation of 14-α-methyl sterols in fungi and may be responsible for the fungistatic activity of fluconazole." ([DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204), versión del 2026-04-02; consultado el 2026-11-19). Según la información farmacológica conocida, el fluconazol es un azol que inhibe la enzima fúngica CYP51 (lanosterol 14-alfa-desmetilasa) y bloquea la síntesis de ergosterol, un componente esencial de la membrana de los hongos.

La queratoconjuntivitis epitelial punteada suele ser de origen viral (adenovirus) o estar asociada a otras alteraciones de la superficie ocular; solo en algunos casos interviene un componente fúngico o microbiano. Un vínculo mecanístico plausible existiría únicamente en esos casos de etiología fúngica, y aun así sería indirecto.

El puntaje alto (0,9924) no constituye evidencia clínica por sí mismo y podría reflejar artefactos del modelo, como la cercanía con otros nodos de antifúngicos o de infecciones oculares. Por ello la predicción no puede contrastarse con la farmacología conocida a partir de los datos disponibles.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin ar-lt-20261225-fluconazol-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Fluconazol como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT05421858](https://clinicaltrials.gov/study/NCT05421858) | A Phase 3 Efficacy and Safety Study of Fosmanogepix for the Treatment of Adult Participants With Candidemia and/or Invasive Candidiasis. | Phase 3 | Recruiting | 450 | Central Hospital de San Isidro Melchor Posse · Buenos Aires Italian Hospital, Department of Infectious Diseases · Cordoba Private University Hospital, Department of Infectious Diseases y 3 centro(s) más | 2024-12-11 – 2028-01-30 |
| [NCT03667690](https://clinicaltrials.gov/study/NCT03667690) | Study of Rezafungin Compared to Caspofungin in Subjects With Candidemia and/or Invasive Candidiasis | Phase 3 | Completed | 199 | Alexander Fleming Specialized Medical Institute · Cordoba Private Hospital · Allende Sanatorium y 2 centro(s) más | 2018-10-07 – 2021-10-07 |
| [NCT00002399](https://clinicaltrials.gov/study/NCT00002399) | A Comparison of SCH 56592 and Fluconazole in the Treatment of Oropharyngeal Candidiasis (OPC) in HIV-Positive Patients | Phase 2 | Completed | 500 | Centro de Micologia / Facultad de Medicina UBA · Hosp Fernandez | – |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-fluconazol-1 -->

## Información de Mercado en Argentina

El fluconazol está comercializado en Argentina. Se registran al menos 20 autorizaciones vigentes de productos de un solo principio activo; la lista puede ser parcial. Las principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 31519 | DAMICOL | 150 mg caps.x 1 | Biol | Vigente |
| 50783 | FUNGOCINA | 150 mg comp.x 8 | Lazar | Vigente |
| 23526 | MUTUM | 150 mg comp.x 4 | Adium | Vigente |
| 16283 | FUNGOCINA | 150 mg comp.x 1 | Lazar | Vigente |
| 16364 | MUTUM | 150 mg comp.x 1 | Adium | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-fluconazol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fluconazol los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Lazar | 5 |
| Laboratorio | Adium | 4 |
| Laboratorio | Biol | 3 |
| Laboratorio | Géminis Farmac. | 2 |
| Laboratorio | Megalabs Argent | 2 |
| Laboratorio | Siegfried | 1 |
| Laboratorio | otros 3 valor(es) | 3 |
| Marca comercial | FUNGOCINA | 5 |
| Marca comercial | MUTUM | 4 |
| Marca comercial | DAMICOL | 3 |
| Marca comercial | NIMIC 150 | 2 |
| Marca comercial | MICORAL FLUCO | 1 |
| Marca comercial | FLUZOL | 1 |
| Marca comercial | otros 4 valor(es) | 4 |
| Principio activo o asociación | fluconazol | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fluconazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo, sin ensayos clínicos ni literatura que estudien directamente esta enfermedad (nivel de evidencia L5). El vínculo mecanístico sería indirecto y limitado a una posible etiología fúngica.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto aprobado en ANMAT (advertencias y contraindicaciones)
- Completar los datos del mecanismo de acción
- Revisión de literatura y de registros de ensayos sobre fluconazol u otros azoles en queratoconjuntivitis, especialmente de origen fúngico
- Evaluar la viabilidad de una vía de administración ocular, ya que no se ha confirmado la compatibilidad de vías
- Una vez completados estos puntos, reevaluar la decisión

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

