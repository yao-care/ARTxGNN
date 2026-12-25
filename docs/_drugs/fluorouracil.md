---
layout: default
title: Fluorouracil
parent: Solo Predicción del Modelo (L5)
nav_order: 148
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Fluorouracil: nueva indicación predicha, rabdomiosarcoma embrionario de tipo botrioide de la vagina (nivel de evidencia L5). Indicación original: Las licencias locales no incluyen texto d…"
monitor_inn: "fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "sickle cell-beta-thalassemia disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome"]
---

# Fluorouracil
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Fluorouracilo: De Carcinoma Basocelular Superficial a Rabdomiosarcoma embrionario de tipo botrioide de la vagina
{: .text-alpha }

## Resumen en Una Frase

Fluorouracilo es un antimetabolito citotóxico, originalmente utilizado en enfermedades de la piel (carcinoma basocelular superficial multifocal, queratosis actínica) y en tumores digestivos (cáncer gástrico, adenocarcinoma de páncreas, metástasis de cáncer de colon).
El modelo TxGNN predice que podría ser efectivo para **rabdomiosarcoma**, con **0 ensayos clínicos** y solo **4 publicaciones** indirectas (revisiones antiguas y un reporte de caso) que lo respaldan.
La evidencia actual es muy limitada y se basa principalmente en la predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Las licencias locales no incluyen texto de indicación aprobada; la base de conocimiento lista carcinoma basocelular superficial multifocal, queratosis actínica y cáncer gástrico, entre otras |
| Nueva Indicación Predicha | Rabdomiosarcoma (la predicción de mayor puntaje es la variante botrioide embrionaria de vagina; la primera con literatura es rabdomiosarcoma general) |
| Puntaje de Predicción TxGNN | 0.9975 (rabdomiosarcoma botrioide embrionario de vagina); 0.9974 (rabdomiosarcoma general) |
| Nivel de Evidencia | L5 (predicción principal); L4 para rabdomiosarcoma general |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluorouracil (traducción no oficial): «El fluorouracilo es un inhibidor metabólico nucleosídico que interfiere con la síntesis del ácido desoxirribonucleico (DNA) y, en menor medida, inhibe la formación del ácido ribonucleico (RNA); estos efectos afectan a las células de crecimiento rápido y pueden provocar la muerte celular. El fluorouracilo se convierte en tres metabolitos activos principales: 5-fluoro-2′-desoxiuridina-5′-monofosfato (FdUMP), 5-fluorouridina-5′trifosfato (FUTP) y 5-fluoro-2′-desoxiuridina-5′-trifosfato (FdUTP).» Texto original en inglés: "Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)." ([DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b), versión del 2026-10-23; consultado el 2026-11-19). Según la información conocida, el fluorouracilo es un antimetabolito que inhibe la timidilato sintasa y se incorpora al ARN y ADN, lo que interrumpe la síntesis de ácidos nucleicos en células de rápida división.

Su eficacia en tumores epiteliales (piel, estómago, páncreas, colon) está comprobada. Mecanísticamente, esa acción citotóxica general podría ser aplicable a un sarcoma proliferativo como el rabdomiosarcoma.

Sin embargo, es importante señalar que el fluorouracilo no es un componente estándar de los esquemas de primera línea para rabdomiosarcoma (tipo VAC/VAI). Por lo tanto, el alto puntaje del modelo no está respaldado por evidencia clínica directa. Las predicciones de síndromes de células falciformes (puntajes idénticos de 0.9962) provienen del modelo TxGNN (aprendizaje profundo) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una señal específica de la enfermedad; además, el perfil de toxicidad del fármaco lo hace poco adecuado para una enfermedad crónica no maligna.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Literatura para rabdomiosarcoma (disease):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [42483493](https://pubmed.ncbi.nlm.nih.gov/42483493/) | 2026 | Reporte de caso | Case Reports in Oncological Medicine | Rabdomiosarcoma lingual en un adulto joven. Doxorrubicina + ifosfamida y luego cisplatino + 5-fluorouracilo produjeron progresión; la respuesta llegó con un tercer esquema (vincristina, actinomicina D y otros). No se demuestra un aporte del fluorouracilo |
| [3884137](https://pubmed.ncbi.nlm.nih.gov/3884137/) | 1985 | Revisión/serie clínica | Cancer | Valor de la quimioterapia adyuvante en sarcomas infantiles, incluido el rabdomiosarcoma |
| [6277228](https://pubmed.ncbi.nlm.nih.gov/6277228/) | 1981 | Revisión | Annals of the Academy of Medicine, Singapore | Curabilidad de cánceres avanzados con quimioterapia, incluidos cánceres infantiles como el rabdomiosarcoma |
| [3951398](https://pubmed.ncbi.nlm.nih.gov/3951398/) | 1986 | Serie de casos retrospectiva | Medical and Pediatric Oncology | Carcinoma nasofaríngeo indiferenciado infantil; relevancia baja para rabdomiosarcoma |

Para otras predicciones (sarcoma hepático, rabdomiosarcoma de vía biliar extrahepática) la literatura recuperada es indirecta: trata histologías distintas (carcinoma de vía biliar, metástasis hepáticas colorrectales), estudios preclínicos en ratones o trabajos no relacionados. El único estudio clínico directo sobre sarcoma hepático es una cohorte retrospectiva de adultos de un solo hospital (PMID 29346784, 2019), donde el aporte del fluorouracilo no está claro.

<!-- review:begin ar-lt-20261225-fluorouracil-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Fluorouracil como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Centro Medico San Roque | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Breast Clinica de la mama · Hospital Universitario Austral · Centro Oncologico Rosario (COR) y 2 centro(s) más | 2008-04 – 2014-07 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0030 · Local Institution - 0028 · Local Institution - 0029 y 4 centro(s) más | 2016-10-12 – 2024-06-06 |
| [NCT00009737](https://clinicaltrials.gov/study/NCT00009737) | A Study of Xeloda (Capecitabine) Compared With 5-Fluorouracil in Combination With Low-Dose Leucovorin in Patients Who Have Undergone Surgery for Colon… | Phase 3 | Completed | 1987 | Buenos Aires | 1998-11 – 2004-04 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Instituto Medico Alexander Fleming ( Site 0307) · Instituto de Investigaciones Metabolicas ( Site 0312) · Fundacion Favaloro - Hospital Universitario ( Site 0302) y 2 centro(s) más | 2018-11-08 – 2025-03-03 |
| [NCT00688740](https://clinicaltrials.gov/study/NCT00688740) | Docetaxel in Node Positive Adjuvant Breast Cancer | Phase 3 | Completed | 1491 | Sanofi-Aventis Administrative Office | 1997-06 – 2010-01 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |
| [NCT00561470](https://clinicaltrials.gov/study/NCT00561470) | Aflibercept Versus Placebo in Combination With Irinotecan and 5-FU in the Treatment of Patients With Metastatic Colorectal Cancer After Failure of an… | Phase 3 | Completed | 1226 | Sanofi-Aventis Investigational Site Number 032003 · Sanofi-Aventis Investigational Site Number 032006 · Sanofi-Aventis Investigational Site Number 032005 y 1 centro(s) más | 2007-11 – 2012-06 |
| [NCT00154102](https://clinicaltrials.gov/study/NCT00154102) | Cetuximab Combined With Irinotecan in First-line Therapy for Metastatic Colorectal Cancer (CRYSTAL) | Phase 3 | Completed | 1221 | Research Site | 2004-05 – 2011-03 |
| [NCT01183780](https://clinicaltrials.gov/study/NCT01183780) | A Study in Second Line Metastatic Colorectal Cancer | Phase 3 | Completed | 1072 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12-02 – 2016-06-20 |
| [NCT05568095](https://clinicaltrials.gov/study/NCT05568095) | A Clinical Trial of a New Combination Treatment, Domvanalimab and Zimberelimab, Plus Chemotherapy, for People With an Upper Gastrointestinal Tract Can… | Phase 3 | Completed | 1040 | Research Site | 2022-11-21 – 2026-08-28 |
| [NCT03143153](https://clinicaltrials.gov/study/NCT03143153) | A Study to Evaluate Efficacy in Subjects With Esophageal Cancer Treated With Nivolumab and Ipilimumab or Nivolumab Combined With Fluorouracil Plus Cis… | Phase 3 | Completed | 970 | Local Institution - 0048 · Local Institution - 0050 · Local Institution - 0087 y 1 centro(s) más | 2017-06-29 – 2025-01-13 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 39 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-fluorouracil-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 40612 | ACLER | cr.x 20 g | Pharmatrix | Vigente |

La tabla muestra 1 de los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (antimetabolito, clase fluoropirimidina) |
| Riesgo de Mielosupresión | Alto en uso sistémico; la base de conocimiento registra trombocitopenia, neutropenia, agranulocitosis y leucopenia como contraindicaciones. La presentación local en crema tiene menor exposición sistémica |
| Clasificación de Emetogenicidad | Baja a moderada (uso sistémico) |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal; considerar la deficiencia de dihidropirimidina deshidrogenasa (DPD) |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto y seguir las regulaciones de manejo de fármacos citotóxicos |

<!-- review:begin ar-lf-20261225-fluorouracil-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fluorouracil los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Pharmatrix | 1 |
| Laboratorio | Cassará | 1 |
| Marca comercial | ACLER | 1 |
| Marca comercial | 5 FU | 1 |
| Principio activo o asociación | fluorouracilo | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fluorouracil-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones / condiciones de riesgo (base de conocimiento, no texto del prospecto)**: enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, leucopenia, enfermedad diarreica, úlcera péptica activa, faringitis, estomatitis, pipiuréter y deficiencia de dihidropirimidina deshidrogenasa.
- **Interacciones farmacológicas**: se identificaron 361 interacciones. Las de nivel moderado incluyen metronidazol y tinidazol; las de nivel menor incluyen cimetidina y levofloxacino. Muchas otras (por ejemplo omeprazol, pantoprazol, metformina, morfina) no tienen nivel clasificado.

Consultar el prospecto para la información de seguridad completa de la presentación local.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya casi solo en el modelo: no hay ensayos clínicos y la literatura es antigua, indirecta o anecdótica. El fluorouracilo no forma parte de los esquemas estándar de rabdomiosarcoma y su toxicidad es considerable. Además, las presentaciones de estos datos en Argentina son de uso tópico (crema y ungüento), no compatibles con el tratamiento sistémico de un sarcoma.

<!-- review:begin ar-lic-20261125-fluorouracil-1 -->

> **Corrección de verificación (2026-11-25)**: Texto original: «Además, la única presentación autorizada en Argentina es una crema, que no es compatible con el tratamiento sistémico de un sarcoma.» Corregido: desde el 2026-11-25 se incorporan a los datos los productos del listado vigente de PAMI posteriores a marzo de 2026, con el mismo criterio de recogida; la frase ya no coincidía con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125-fluorouracil-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank
- Prospecto de ANMAT con advertencias y contraindicaciones
- Revisión de literatura específica sobre fluorouracilo en rabdomiosarcoma y sarcomas de tejidos blandos
- Evaluación de la compatibilidad de vía de administración (se requeriría formulación sistémica)
- Datos preclínicos o ensayos exploratorios que respalden eficacia y relación riesgo-beneficio

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |
| 2026-11-25 | «la única presentación … una crema» → crema y ungüento | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

