---
layout: default
title: Ezetimibe
parent: Solo Predicción del Modelo (L5)
nav_order: 140
evidence_level: L5
indication_count: 1
monitor_inn: "EZETIMIBE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-25
description: "Ezetimibe: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (nivel de evidencia L5). Indicación original: Hiperlipidemia"
---

# Ezetimibe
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

## Ezetimibe: De Hiperlipidemia a Deficiencia de la Proteína de Transferencia de Ésteres de Colesterol
{: .text-alpha }

## Resumen en Una Frase

Ezetimibe es un fármaco hipolipemiante utilizado originalmente para tratar la hiperlipidemia y la hipercolesterolemia familiar. El modelo TxGNN predice que podría ser efectivo para la **deficiencia de la proteína de transferencia de ésteres de colesterol (CETP)**, pero no hay **ningún ensayo clínico** ni estudio que aborde directamente esta enfermedad; solo hay **2 publicaciones** de contexto general sobre lípidos.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hiperlipidemia (según las relaciones registradas en el grafo de conocimiento; las licencias locales no incluyen texto de indicación) |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol |
| Puntaje de Predicción TxGNN | 0,9909 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ezetimibe (traducción no oficial): «La ezetimiba reduce el colesterol en sangre al inhibir la absorción del colesterol en el intestino delgado. Se ha demostrado que la diana molecular de la ezetimiba es el transportador de esteroles Niemann-Pick C1-Like 1 (NPC1L1), que participa en la captación intestinal del colesterol y de los fitoesteroles.» Texto original en inglés: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9), versión del 2026-10-08; consultado el 2026-11-19). Según el conocimiento general, ezetimibe inhibe la absorción intestinal de colesterol mediada por NPC1L1 y reduce el colesterol LDL.

La deficiencia de CETP es una condición genética en la que la transferencia de ésteres de colesterol desde las HDL hacia las lipoproteínas con apoB está alterada, lo que suele producir HDL-C elevado y LDL-C más bajo. Ambas situaciones comparten vías del metabolismo lipídico, lo que probablemente explica el puntaje alto del modelo.

Sin embargo, la deficiencia de CETP habitualmente no se reconoce como una enfermedad que requiera tratamiento. No existe una justificación terapéutica clara para ezetimibe, y la puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. La relación con la indicación original es indirecta.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Revisión | European Heart Journal | Panorama de dianas para reducir lípidos (LDL-C, triglicéridos, apoB, Lp(a)); no estudia directamente la deficiencia de CETP |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Estudio animal | Int J Mol Sci | Modelo de hámster con deficiencia heterocigota de Ldlr para evaluar un anticuerpo anti-PCSK9; no evalúa ezetimibe en deficiencia de CETP |

Ninguna de las publicaciones estudia directamente la enfermedad predicha.

<!-- review:begin ar-lt-20261225-ezetimibe-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ezetimibe como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT06450366](https://clinicaltrials.gov/study/NCT06450366) | A Study to Evaluate the Efficacy and Safety of Enlicitide (MK-0616, Oral PCSK9 Inhibitor) Compared With Ezetimibe or Bempedoic Acid or Ezetimibe and B… | Phase 3 | Completed | 301 | Instituto de Investigaciones Clínicas Mar del Plata ( Site 1002) · CIPREC-CIPREC Sede Arenales ( Site 1000) · Fundacion Estudios Clinicos ( Site 1001) | 2024-07-08 – 2025-03-28 |
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Optimising Metabolic Management for People With Human Immunodeficiency Virus (HIV) on Integrase Based Antiretroviral Therapy (ART) | Phase 3 | Active Not Recruiting | 300 | Hospital Ramos Mejía | 2024-12-16 – 2027-12 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :0320001 | 2018-05-31 – 2022-08-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-ezetimibe-1 -->

## Información de Mercado en Argentina

La lista de autorizaciones es parcial (las cifras están en el resumen rápido); los registros no incluyen texto de indicación aprobada. Se muestran las 5 principales:

<!-- review:begin ar-lic-20261125b-ezetimibe-1 -->

> **Corrección de verificación (2026-11-25)**: Texto original: «La lista de autorizaciones es parcial (se muestran 20 registros, con al menos 20 en total);» Corregido: los datos de este medicamento solo incluyen una parte de los productos del listado de PAMI, y la frase daba como total o como número de filas mostradas una cifra fija que no coincide con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125b-ezetimibe-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 33428 | ZETIA | 10 mg comp.x 28 | Organon Arg. | Vigente |
| 35857 | EZETROL | 10 mg comp.x 30 | Organon Arg. | Vigente |
| 35799 | VADEL | 10 mg comp.x 30 | Teva Argentina | Vigente |
| 36512 | ALIPAS | 10 mg comp.x 30 | Laboratorios Be | Vigente |
| 33900 | TRILIP | 10 mg comp.x 30 | Elea | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-ezetimibe-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Ezetimibe los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Teva Argentina | 3 |
| Laboratorio | Roemmers | 3 |
| Laboratorio | Organon Arg. | 2 |
| Laboratorio | Laboratorios Be | 2 |
| Laboratorio | Elea | 1 |
| Laboratorio | Casasco | 1 |
| Laboratorio | otros 8 valor(es) | 8 |
| Marca comercial | VASOTENAL EZ | 2 |
| Marca comercial | ZETIA | 1 |
| Marca comercial | EZETROL | 1 |
| Marca comercial | VADEL | 1 |
| Marca comercial | ALIPAS | 1 |
| Marca comercial | TRILIP | 1 |
| Marca comercial | otros 13 valor(es) | 13 |
| Principio activo o asociación | ezetimibe | 9 |
| Principio activo o asociación | rosuvastatina+ezetimibe | 7 |
| Principio activo o asociación | ezetimibe+simvastatin | 3 |
| Principio activo o asociación | atorvastatín+ezetimibe | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-ezetimibe-1 -->

## Consideraciones de Seguridad

- **Enfermedades con contraindicación registrada en el grafo de conocimiento** (no proviene del texto del prospecto): pancreatitis, enfermedad hepática, enfermedad de la vesícula biliar, miopatía, enfermedades musculares y del músculo esquelético, parálisis periódica familiar, abuso/dependencia de sustancias, rabdomiólisis y fascitis nodular.
- **Interacciones farmacológicas** (100 registradas; se destacan las de nivel moderado): ácido quenodesoxicólico, eluxadolina, rosuvastatina y simvastatina. Otras interacciones tienen nivel no clasificado, por ejemplo calcitriol, pantoprazol, glimepirida, metformina y omeprazol.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- La predicción se basa solo en el modelo (L5): no hay ensayos ni estudios que aborden directamente la deficiencia de CETP, y esta condición no suele requerir tratamiento.

**Para avanzar se necesita:**
- Justificar clínicamente si la deficiencia de CETP constituye una necesidad terapéutica real.
- Datos del mecanismo de acción y análisis mecanístico específico.
- Revisión del prospecto aprobado por ANMAT (advertencias y contraindicaciones).
- Evidencia directa (preclínica o clínica) sobre ezetimibe en esta condición.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |
| 2026-11-25 | «se muestran 20» → sin cifra | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

