---
layout: default
title: Omeprazol
parent: Solo Predicción del Modelo (L5)
nav_order: 282
evidence_level: L5
indication_count: 1
drugbank_id: DB00338
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-11-25
description: "Omeprazol: nueva indicación predicha, obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 13 (en el listado vigente: 13)"
---

# Omeprazol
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

## Omeprazol: obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Omeprazol es un inhibidor de la bomba de protones que suprime la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser útil para **obstrucción duodenal (duodenal obstruction)**, pero ningún estudio citado la evalúa directamente: hay **1 ensayo clínico** de relevancia baja y **5 publicaciones** (reportes de caso, revisiones y una serie pequeña) de apoyo indirecto.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (13 de 13) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 13 (vigentes: 13) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Omeprazol es un inhibidor de la bomba de protones (IBP) que reduce la secreción de ácido gástrico. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Omeprazol (traducción no oficial): «El omeprazol pertenece a una clase de compuestos antisecretores, los bencimidazoles sustituidos, que suprimen la secreción de ácido gástrico mediante la inhibición específica del sistema enzimático H + /K + ATPasa en la superficie secretora de la célula parietal gástrica. Dado que este sistema enzimático se considera la bomba de ácido (protones) de la mucosa gástrica, el omeprazol se ha caracterizado como un inhibidor de la bomba de ácido gástrico, en el sentido de que bloquea el paso final de la producción de ácido.» Texto original en inglés: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179), versión del 2024-03-19; consultado el 2026-11-19).

La obstrucción (estenosis) duodenal es con frecuencia una complicación de la enfermedad ulcerosa péptica. Suprimir el ácido podría disminuir la actividad de la úlcera, la inflamación y el edema que contribuyen a la obstrucción. Es un vínculo indirecto, basado en una enfermedad cercana y no en la obstrucción en sí.

Hay límites importantes: los IBP no resuelven una estenosis fibrótica fija, y no se esperaría respuesta en obstrucciones de origen estructural o maligno (por ejemplo, estenosis por enfermedad de Crohn). El puntaje alto (0,9964) es una predicción computacional y no sustituye la evidencia clínica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00557921](https://clinicaltrials.gov/study/NCT00557921) | Fase 3 | Terminado | 5000 | COGENT-1: clopidogrel + omeprazol frente a clopidogrel para reducir sangrado gastrointestinal y úlcera sintomática en pacientes con aspirina. No estudia obstrucción duodenal y fue terminado antes de tiempo; relevancia baja. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7795284](https://pubmed.ncbi.nlm.nih.gov/7795284/) | 1995 | Cohorte (caso clínico) | Ital J Gastroenterol | Adolescente con úlcera duodenal y estenosis del bulbo; 4 meses de omeprazol 40 mg no modificaron el cuadro, y la erradicación de *H. pylori* con triple terapia resolvió úlcera y estenosis. |
| [1475769](https://pubmed.ncbi.nlm.nih.gov/1475769/) | 1992 | Revisión | Ther Umsch | Diagnóstico de la úlcera péptica; menciona la obstrucción de salida gástrica y el papel de la endoscopia y los estudios contrastados. |
| [9005711](https://pubmed.ncbi.nlm.nih.gov/9005711/) | 1996 | Revisión (caso) | Acta Med Port | Enfermedad de Crohn gastroduodenal con obstrucción de salida gástrica; prednisolona y omeprazol fracasaron y se requirió cirugía. |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Reporte de caso | Surg Today | Crohn duodenal con obstrucción persistente de salida gástrica, resuelta con cirugía. |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Reporte de caso | Surg Endosc | Úlcera marginal gigante tras gastroenterostomía; la obstrucción es una de sus complicaciones. |

En conjunto, esta literatura no muestra beneficio de omeprazol en la obstrucción duodenal; en dos casos el omeprazol no resolvió el cuadro.

<!-- review:begin ar-lt-20261225-omeprazol-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Omeprazol como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | Instituto Cardiovascular de Buenos Aires · Clinica Parra - Centro de Investigaciones · Sanatorio San Martin y 2 centro(s) más | 2013-01 – 2018-03-01 |
| [NCT05646862](https://clinicaltrials.gov/study/NCT05646862) | A Study Evaluating the Efficacy and Safety of Inavolisib Plus Fulvestrant Compared With Alpelisib Plus Fulvestrant in Participants With HR-Positive, H… | Phase 3 | Recruiting | 420 | Centro de Investigaciones Médicas y Desarrollo LC S.R.L · Centro Oncologico Korben · Fundacion CORI para la Investigacion y Prevencion del Cancer y 5 centro(s) más | 2023-06-07 – 2029-03-30 |
| [NCT05487235](https://clinicaltrials.gov/study/NCT05487235) | A Study to Evaluate the Safety, Pharmacokinetics, and Activity of GDC-1971 in Combination With Atezolizumab in Participants With Locally Advanced or M… | Phase 1 | Completed | 57 | Sanatorio Allende · Fundacion CORI para la Investigacion y Prevencion del Cancer · Centro Medico IPAM | 2022-08-17 – 2025-06-23 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-omeprazol-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 53945 | ULCOZOL 20 | pvo.p/susp.oral x30 sob. | Bagó | Vigente |
| 24356 | OMEPRAZOL RICHET | 40 mg IV f.a.x 1 | Richet | Vigente |
| 46116 | DIOXAFLEX PROTECT | cáps.x 10 | Bagó | Vigente |
| 50468 | BLOKIUM PROTECT | cáps.x 30 | Casasco | Vigente |
| 52115 | BLOKIUM PROTECT | cáps.x 10 | Casasco | Vigente |

La tabla muestra 5 de los 13 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

La mayoría de los productos son asociaciones de omeprazol con bicarbonato de sodio o con diclofenac sódico; también hay productos de omeprazol como único principio activo.

<!-- review:begin ar-lic-20261124-omeprazol-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Se muestran 5 de las 11 autorizaciones vigentes (todas de producto de un solo principio activo).» Corregido: según los datos (listado de medicamentos de PAMI), ULCOZOL RAPID, GASTEC RAPIDO y ULCOZOL SUSP (con bicarbonato de sodio) y DIOXAFLEX PROTECT y BLOKIUM PROTECT (con diclofenac sódico) son asociaciones; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-omeprazol-1 -->

<!-- review:begin ar-lf-20261225-omeprazol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Omeprazol los datos contienen 13 producto(s): 13 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Bagó | 6 |
| Laboratorio | Casasco | 4 |
| Laboratorio | Laboratorios Be | 2 |
| Laboratorio | Richet | 1 |
| Marca comercial | DIOXAFLEX PROTECT | 2 |
| Marca comercial | BLOKIUM PROTECT | 2 |
| Marca comercial | ULCOZOL RAPID 20 | 2 |
| Marca comercial | GASTEC RAPIDO | 2 |
| Marca comercial | DANLOX RAPIDO | 2 |
| Marca comercial | ULCOZOL 20 | 1 |
| Marca comercial | otros 2 valor(es) | 2 |
| Principio activo o asociación | omeprazol+sodio,bicarbonato | 7 |
| Principio activo o asociación | diclofenac sódico+omeprazol | 4 |
| Principio activo o asociación | omeprazol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 13 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-omeprazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio citado evalúa directamente la obstrucción duodenal: el único ensayo es de relevancia baja y fue terminado, y la literatura son casos aislados donde omeprazol no resolvió la obstrucción. El puntaje alto del modelo no basta por sí solo.

**Para avanzar se necesita:**
- Estudios clínicos que evalúen omeprazol específicamente en obstrucción duodenal, distinguiendo causa péptica de causas fibróticas o malignas
- Datos de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)
- Datos del mecanismo de acción para analizar mejor el vínculo mecanístico
- Texto de indicaciones aprobadas en los registros locales

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-11-24 | «todas de un solo principio activo» → mayoría asociaciones | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 13 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

