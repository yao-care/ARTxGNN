---
layout: default
title: Etonogestrel
parent: Solo Predicción del Modelo (L5)
nav_order: 138
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Etonogestrel: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en las autorizaciones registradas"
monitor_inn: "ETONOGESTREL"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "apocrine adenosis of breast", "blunt duct adenosis of breast", "benign mammary dysplasia"]
---

# Etonogestrel
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Etonogestrel: De Indicación Original No Especificada a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Etonogestrel es un progestágeno (metabolito activo del desogestrel) comercializado en Argentina en forma de anillo vaginal; en los datos compilados no figura el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero no hay **ensayos clínicos** y la única publicación asociada no guarda relación con el fármaco ni con la enfermedad.
La predicción probablemente refleja un efecto farmacodinámico conocido (la amenorrea como efecto del fármaco) y no una indicación terapéutica real.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las autorizaciones registradas |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Etonogestrel (traducción no oficial): «El efecto anticonceptivo de NEXPLANON se logra mediante la supresión de la ovulación, el aumento de la viscosidad del moco cervical y alteraciones en el endometrio.» Texto original en inglés: "The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium." ([DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594), versión del 2026-05-28; consultado el 2026-11-19). Según la información conocida, etonogestrel es un progestágeno que suprime la ovulación y adelgaza el endometrio.

La alta puntuación del modelo probablemente refleja una asociación farmacodinámica o de efecto adverso: la amenorrea es un efecto bien conocido de los métodos con etonogestrel. Sin embargo, usar un fármaco para inducir amenorrea (por ejemplo, para controlar el sangrado) es un objetivo distinto de tratar la amenorrea patológica, que normalmente exige corregir la causa subyacente (hipotalámica, hormonal o anatómica). Por ello, un vínculo terapéutico no está respaldado.

Otras predicciones del modelo TxGNN (aprendizaje profundo), todas con nivel L5, sin ensayos ni literatura, son enfermedad fibroquística de la mama (0.9961), adenosis apocrina de la mama (0.9929), adenosis de conductos romos de la mama (0.9929) y displasia mamaria benigna (0.9921). Su fundamento es débil: las puntuaciones provienen del modelo TxGNN (aprendizaje profundo) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | Protocolo de ECA | Trials | Protocolo del estudio COVA sobre BIO101 para prevenir el deterioro respiratorio en COVID-19. No guarda relación con etonogestrel ni con amenorrea. |

<!-- review:begin ar-lt-20261225-etonogestrel-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Etonogestrel como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00651807](https://clinicaltrials.gov/study/NCT00651807) | A Trial to Investigate the Effectiveness and Safety of Org 3236 (Etonogestrel) Tablets in Men With Urinary Complaints Suggestive of a Benign Enlargeme… | Phase 2 | Terminated | 16 | Instituto Médico Especializado | 2008-03 – 2008-08 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-etonogestrel-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 55887 | ELLERING | anillo vaginal sob.x 1 | Elea | Vigente |
| 51084 | CIRCLET | anillo vaginal sob.x 1 | Bagó | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-etonogestrel-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Etonogestrel los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Elea | 1 |
| Laboratorio | Bagó | 1 |
| Marca comercial | ELLERING | 1 |
| Marca comercial | CIRCLET | 1 |
| Principio activo o asociación | etonogestrel+etinilestradiol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-etonogestrel-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (asociaciones fármaco-enfermedad del grafo de conocimiento, no texto del prospecto): hipertensión, epilepsia, trastornos de ansiedad y distimia, porfiria, enfermedad renal, enfermedad hepática y de la vesícula biliar, lupus eritematoso sistémico, asma, diabetes mellitus y cetoacidosis diabética, hipertrigliceridemia e hiperlipidemia, carcinoma de mama femenino, tromboflebitis, migraña, enfermedad arterial coronaria y obesidad.
- **Interacciones farmacológicas**: se identificaron 100 interacciones, de las que se muestran las principales, todas de nivel moderado: antidiabéticos (acarbosa, metformina, clorpropamida, glimepirida, alogliptina, saxagliptina, canagliflozina, dapagliflozina, empagliflozina), agonistas de GLP-1 (albiglutida, dulaglutida, semaglutida), insulinas (aspart, degludec, detemir, glargina, glulisina), aprepitant, claritromicina y linaclotida.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se sustenta solo en el modelo (L5), sin ensayos clínicos y con una única publicación irrelevante. Además, la amenorrea parece ser un efecto del fármaco y no un objetivo terapéutico.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias, contraindicaciones e indicación aprobada), indispensable para el cribado de seguridad
- Completar los datos del mecanismo de acción
- Definir si el objetivo es tratar la amenorrea patológica o inducir amenorrea de forma controlada (por ejemplo, control del sangrado)
- Realizar una búsqueda bibliográfica dirigida a etonogestrel y las afecciones mamarias benignas o los trastornos menstruales

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

