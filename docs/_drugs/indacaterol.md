---
layout: default
title: Indacaterol
parent: Solo Predicción del Modelo (L5)
nav_order: 165
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Indacaterol: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (NSIAD) (nivel de evidencia L5). Indicación original: No consignada en las autorizaciones de ANMAT (fármaco br…"
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
---

# Indacaterol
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

## Indacaterol: De Agonista Beta2 de Acción Ultra-Prolongada a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Indacaterol es un agonista beta2-adrenérgico de acción ultra-prolongada, comercializado en Argentina como Onbrize Breezhaler en cápsulas para inhalación. Las autorizaciones locales no consignan el texto de la indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (NSIAD)**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección. Se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consignada en las autorizaciones de ANMAT (fármaco broncodilatador inhalado) |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (NSIAD) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Indacaterol es un agonista beta2-adrenérgico de acción ultra-prolongada. Activa los receptores beta2 del músculo liso de las vías aéreas, aumenta el AMPc y produce broncodilatación sostenida. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Indacaterol es (traducción no oficial): «Agonista de los receptores adrenérgicos beta-2». Texto original en inglés: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; consultado el 2026-12-01).

El NSIAD está causado por mutaciones activadoras del receptor V2 de vasopresina (AVPR2), que señaliza a través de la vía Gs/AMPc. Mecanísticamente, el agonismo beta2 no suprimiría esta vía y, de hecho, podría sumar señalización de AMPc. **Por lo tanto, no existe una justificación clara de beneficio.** El puntaje alto del modelo no está respaldado por un vínculo biológico identificable.

Hay que interpretar la predicción con cautela. La puntuación procede del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un efecto terapéutico real.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin ar-lt-20261225-indacaterol-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Indacaterol como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT01555138](https://clinicaltrials.gov/study/NCT01555138) | Comparison of Indacaterol 150 mcg Once Daily (o.d.) With Salmeterol/Fluticasone Propionate 50 mcg/500 mcg Twice Daily (b.i.d.) | Phase 4 | Completed | 581 | Novartis Investigative Site | 2012-02 – 2014-02 |
| [NCT02055352](https://clinicaltrials.gov/study/NCT02055352) | Study to Evaluate Efficacy/Safety of Combination Budesonide/Indacaterol vs Fluticasone/Salmeterol in Patients With COPD | Phase 4 | Completed | 222 | Novartis Investigative Site | 2014-05-30 – 2016-01-26 |
| [NCT00845728](https://clinicaltrials.gov/study/NCT00845728) | Exacerbation Study | Phase 3 | Completed | 3439 | Novartis Investigative Site | 2009-03 – 2012-07 |
| [NCT00463567](https://clinicaltrials.gov/study/NCT00463567) | 26 Week Efficacy, Safety and Tolerability Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2/3 | Completed | 2059 | Novartis Investigator Site · Novartis | 2007-04 – 2008-08 |
| [NCT00393458](https://clinicaltrials.gov/study/NCT00393458) | Efficacy, Safety, and Tolerability of Once Daily Indacaterol in Chronic Obstructive Pulmonary Disease (COPD) Using Formoterol Twice Daily as Active Co… | Phase 3 | Completed | 1732 | Novartis Investigator Site · Novartis | 2006-10 – 2008-07 |
| [NCT00846586](https://clinicaltrials.gov/study/NCT00846586) | Efficacy and Safety of Indacaterol Plus Tiotropium Versus Tiotropium Alone in Patients With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 1134 | Novartis Investigative Site | 2009-03 – 2010-03 |
| [NCT02257385](https://clinicaltrials.gov/study/NCT02257385) | Comparative Study of Umeclidinium/Vilanterol (UMEC/VI) in a Fixed Dose Combination With Indacaterol Plus Tiotropium | Phase 3 | Completed | 967 | GSK Investigational Site | 2014-10-15 – 2015-05-04 |
| [NCT00529529](https://clinicaltrials.gov/study/NCT00529529) | Safety of Indacaterol in Patients (≥ 12 Years) With Moderate to Severe Persistent Asthma | Phase 3 | Completed | 805 | Novartis Investigator Site | 2007-09 – 2008-08 |
| [NCT00677807](https://clinicaltrials.gov/study/NCT00677807) | Safety, Tolerability and Efficacy of Indacaterol in Patients With Moderate-to-severe Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 415 | Novartis Investigative site | 2008-05 – 2009-03 |
| [NCT00557466](https://clinicaltrials.gov/study/NCT00557466) | A Dose Ranging Trial of 4 Doses of Indacaterol Delivered Via the TWISTHALER® Device in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2 | Completed | 568 | Novartis Investigator site | 2007-10 – 2008-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 10 registros; la tabla muestra 10, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-indacaterol-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 45706 | ONBRIZE BREEZHALER | 300 mcg cáps.p/inh.x30 | Novartis | Vigente |
| 45705 | ONBRIZE BREEZHALER | 150 mcg cáps.p/inh.x30 | Novartis | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de monofármaco y pertenecen a Novartis; el estado de cada uno está en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-indacaterol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Ambas autorizaciones están vigentes, son de monofármaco y pertenecen a Novartis.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-indacaterol-1 -->

---

<!-- review:begin ar-lf-20261225-indacaterol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Indacaterol los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Novartis | 2 |
| Marca comercial | ONBRIZE BREEZHALER | 2 |
| Principio activo o asociación | indacaterol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-indacaterol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (PrimeKG, no texto de prospecto)**: hipertensión, síndrome de QT largo (incluido el familiar), epilepsia, hiperglucemia, diabetes mellitus, cetoacidosis diabética, déficit de potasio, paro cardíaco súbito, enfermedad de la conducción cardíaca, tirotoxicosis/hipertiroidismo/enfermedad de Graves y enfermedad coronaria.
- **Interacciones farmacológicas** (100 registradas; se resumen las principales):
  - **Moderadas**: antidiabéticos (acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina, saxagliptina), epinefrina, isometepteno, famotidina y claritromicina.
  - **Menores**: corticoides (hidrocortisona, triamcinolona, dexametasona, beclometasona, betametasona, budesonida) y aprepitant.
- Además, la cefalea es un efecto adverso conocido de los agonistas beta2.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para NSIAD carece de ensayos, literatura y mecanismo plausible (L5). Además, el agonismo beta2 podría reforzar la señalización de AMPc que impulsa la enfermedad.

**Para avanzar se necesita:**
- Una hipótesis mecanística sólida que explique cómo un agonista beta2 podría beneficiar el NSIAD, o la descartaría.
- Estudios preclínicos (por ejemplo, en modelos celulares con AVPR2 activado).
- El texto de la indicación aprobada y las advertencias y contraindicaciones del prospecto de ANMAT.
- Datos formales del mecanismo de acción.

**Nota complementaria:** entre las otras predicciones del modelo, la de **enfermedad bronquial** (puntaje 0.9918) tiene respaldo clínico amplio, con ensayos de Fase 3 y literatura sobre asma. Sin embargo, corresponde en gran parte a un uso ya conocido de indacaterol. En asma se respalda sobre todo mediante combinaciones con corticoide inhalado, no como monoterapia.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «ambas vigentes» → monofármaco, Novartis; estado en la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 10 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

