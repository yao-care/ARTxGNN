---
layout: default
title: Budesonide
parent: Solo Predicción del Modelo (L5)
nav_order: 66
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Budesonide: nueva indicación predicha, Eccema atópico (nivel de evidencia L5). Indicación original: Enfermedad de Crohn, enfermedad inflamatoria intestinal, asma…"
monitor_inn: "BUDESONIDE"
predicted_indications: ["atopic eczema", "bronchitis", "dermatitis, atopic", "polyp of vocal cord", "polyp of middle ear", "epulis", "fibroepithelial polyp", "uterine polyp", "polyp of frontal sinus", "polyp of external auditory canal"]
---

# Budesonide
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

## Budesonida: De Enfermedad de Crohn y Asma a Eccema Atópico
{: .text-alpha }

## Resumen en Una Frase

La budesonida es un glucocorticoide utilizado originalmente en la enfermedad de Crohn, la enfermedad inflamatoria intestinal, el asma y la rinitis alérgica.
El modelo TxGNN predice que podría ser efectiva para **eccema atópico**, pero la evidencia directa es muy limitada: **0 ensayos clínicos** y **20 publicaciones**, en su mayoría indirectas (revisiones, estudios de sensibilización de contacto y un trabajo preclínico de formulación).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Enfermedad de Crohn, enfermedad inflamatoria intestinal, asma, rinitis alérgica (las autorizaciones locales no incluyen texto de indicación) |
| Nueva Indicación Predicha | Eccema atópico |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Budesonide (traducción no oficial): «La budesonida es un corticosteroide antiinflamatorio que presenta una potente actividad glucocorticoide y una débil actividad mineralocorticoide. En modelos estándar in vitro y en animales, la budesonida tiene una afinidad por el receptor de glucocorticoides aproximadamente 200 veces mayor y una potencia antiinflamatoria tópica 1000 veces mayor que el cortisol (ensayo de edema auricular inducido por aceite de crotón en ratas).» Texto original en inglés: "Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay)." ([DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da), versión del 2026-06-10; consultado el 2026-11-19). Según la información conocida, la budesonida es un glucocorticoide con actividad antiinflamatoria e inmunosupresora amplia. Su eficacia en enfermedades inflamatorias del intestino y de las vías respiratorias está comprobada.

El eccema atópico es una enfermedad inflamatoria de la piel dirigida por citocinas Th2, con participación de eosinófilos y mastocitos. Mecanísticamente, la supresión de esas vías es biológicamente plausible. Esa es la misma lógica que respalda su uso en asma y rinitis alérgica, que son también enfermedades atópicas.

Conviene interpretar el puntaje alto con cautela. Refleja principalmente la similitud de clase entre corticosteroides y no datos clínicos específicos de budesonida. Además, los corticosteroides tópicos ya son un tratamiento establecido para esta condición, por lo que la novedad del reposicionamiento es baja.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Las publicaciones disponibles son indirectas. Ninguna demuestra eficacia clínica de la budesonida en eccema atópico.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38275852](https://pubmed.ncbi.nlm.nih.gov/38275852/) | 2024 | Estudio preclínico de formulación | Gels | Nanopartículas de budesonida sensibles al pH en hidrogeles para terapia local de dermatitis atópica pediátrica. |
| [35056927](https://pubmed.ncbi.nlm.nih.gov/35056927/) | 2021 | Estudio ex vivo | Pharmaceutics | Estrategias con ciclodextrina e hidrogeles de poloxámero para mejorar la retención cutánea de budesonida. |
| [9496795](https://pubmed.ncbi.nlm.nih.gov/9496795/) | 1998 | Estudio clínico abierto | Pediatric Dermatology | En 14 niños con dermatitis atópica, se evaluó con knemometría si la budesonida tópica afecta el crecimiento a corto plazo. |
| [16428071](https://pubmed.ncbi.nlm.nih.gov/16428071/) | 2006 | Estudio in vitro | Int Immunopharmacol | La budesonida, a diferencia del tacrolimus, modifica funciones inmunes de queratinocitos humanos normales. |
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Revisión | Neuroimmunomodulation | Corticosteroides intranasales y supresión adrenal en enfermedades alérgicas, incluida la dermatitis atópica. |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | Revisión | Allergy | Alergia de contacto e inmediata a corticosteroides en pacientes con asma. |
| [31705907](https://pubmed.ncbi.nlm.nih.gov/31705907/) | 2020 | Revisión | J Allergy Clin Immunol | Terapias emergentes para esofagitis eosinofílica, incluidas formulaciones de esteroides tópicos. Es una enfermedad distinta. |
| [33931866](https://pubmed.ncbi.nlm.nih.gov/33931866/) | 2021 | Estudio de pruebas de parche | Contact Dermatitis | La budesonida es marcador de hipersensibilidad a corticosteroides, con tendencia decreciente de alergia en las últimas dos décadas. |
| [9543750](https://pubmed.ncbi.nlm.nih.gov/9543750/) | 1997 | Revisión | Ned Tijdschr Geneeskd | La alergia de contacto a corticosteroides no es rara, sobre todo en personas con dermatitis atópica de larga data. |
| [37927648](https://pubmed.ncbi.nlm.nih.gov/37927648/) | 2023 | Reporte de caso | Cureus | Reacción de hipersensibilidad tipo I (angioedema y urticaria) inducida por un corticosteroide en un paciente con dermatitis atópica. |

<!-- review:begin ar-lt-20261225-budesonide-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Budesonide como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00542880](https://clinicaltrials.gov/study/NCT00542880) | Evaluation of Onset of Effect in Patients With Severe Chronic Obstructive Pulmonary Disease (COPD) Treated With Symbicort® Compared to Seretide® | Phase 4 | Completed | 442 | Research Site | 2007-09 – 2008-08 |
| [NCT02233803](https://clinicaltrials.gov/study/NCT02233803) | A Non-inferiority Study to Evaluate Efficacy, Safety and Tolerability of NEUMOTEROL® 400 and SYMBICORT® Forte in Adults With Asthma | Phase 4 | Completed | 239 | GSK Investigational Site | 2014-11-14 – 2015-12-11 |
| [NCT02055352](https://clinicaltrials.gov/study/NCT02055352) | Study to Evaluate Efficacy/Safety of Combination Budesonide/Indacaterol vs Fluticasone/Salmeterol in Patients With COPD | Phase 4 | Completed | 222 | Novartis Investigative Site | 2014-05-30 – 2016-01-26 |
| [NCT04355637](https://clinicaltrials.gov/study/NCT04355637) | Inhaled Corticosteroid Treatment of COVID19 Patients With Pneumonia | Phase 4 | Completed | 120 | Hospital de Infecciosas "Francisco Javier Muñiz" · CEMIC (Centro de Educación Médica e Investigaciones Clínicas "Norberto Quirno") · Hospital de Rehabilitación Respiratoria "María Ferrer" y 4 centro(s) más | 2020-04-21 – 2021-06-30 |
| [NCT01444430](https://clinicaltrials.gov/study/NCT01444430) | A 6 Month Safety Study Comparing Symbicort With Inhaled Corticosteroid Only in Asthmatic Adults and Adolescents | Phase 3 | Completed | 12460 | Research Site | 2011-12 – 2015-10 |
| [NCT03769090](https://clinicaltrials.gov/study/NCT03769090) | A Study to Assess the Efficacy and Safety of Budesonide/Albuterol Metered-dose Inhaler (BDA MDI/PT027) in Adults and Children 4 Years of Age or Older… | Phase 3 | Completed | 3132 | Research Site | 2018-12-13 – 2022-02-07 |
| [NCT00242775](https://clinicaltrials.gov/study/NCT00242775) | Comparison of the Efficacy/Safety of Symbicort® Turbuhaler®,Seretide™ Diskus™ 50/500 µg & Terbutaline Turbuhaler® 0.4 mg | Phase 3 | Completed | 2100 | Research Site | 2005-05 – 2006-05 |
| [NCT00419744](https://clinicaltrials.gov/study/NCT00419744) | A Comparison of SYMBICORT® pMDI With Formoterol Turbuhaler® in Subjects With COPD | Phase 3 | Completed | 1200 | Research Site | 2007-01 – 2009-08 |
| [NCT03847896](https://clinicaltrials.gov/study/NCT03847896) | A Study to Assess the Efficacy and Safety of Budesonide/Albuterol Metered Dose Inhaler (BDA MDI/PT027) Used 4 Times Daily in Adults and Children 4 Yea… | Phase 3 | Completed | 1001 | Research Site | 2019-03-20 – 2021-07-20 |
| [NCT06473779](https://clinicaltrials.gov/study/NCT06473779) | Open-label Study to Assess Reduction of Background Asthma Medication While Sustaining Asthma Control and Clinical Remission With Tezepelumab in Patien… | Phase 3 | Active Not Recruiting | 310 | Research Site | 2024-09-30 – 2027-06-25 |
| [NCT05562466](https://clinicaltrials.gov/study/NCT05562466) | A Study to Evaluate the Efficacy and Safety of QMF149 (Indacaterol Acetate/Mometasone Furoate) Versus Budesonide in Children From 6 to Less Than 12 Ye… | Phase 3 | Recruiting | 200 | Novartis Investigative Site | 2023-05-11 – 2028-05-30 |
| [NCT06676319](https://clinicaltrials.gov/study/NCT06676319) | Study of Lunsekimig (SAR443765) Compared With Placebo in Adults With High-risk Asthma | Phase 2 | Active Not Recruiting | 556 | Investigational Site Number : 0320007 · Investigational Site Number : 0320013 · Investigational Site Number : 0320006 y 13 centro(s) más | 2024-11-07 – 2027-07-19 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 12 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-budesonide-1 -->

## Información de Mercado en Argentina

Se registran productos de budesonida como único principio activo y también asociaciones con formoterol; la lista de estos datos es parcial. A continuación se muestran 5 de ellas. Ninguna incluye texto de indicación aprobada en los datos compilados.

<!-- review:begin ar-lic-20261124-budesonide-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Se registran 20 autorizaciones vigentes, todas de monofármaco.» Corregido: según los datos (listado de medicamentos de PAMI), el listado de PAMI incluye asociaciones de budesonida con formoterol; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-budesonide-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 46033 | AEROVIAL HFA | aer.x 200 ds.+adap.buc. | Lab Internacion | Vigente |
| 22488 | RINO-B 50 | aerosol x 200 dosis | Elea | Vigente |
| 28697 | HYPERSOL B 50 | spray nasal x 200 dosis | Cassará | Vigente |
| 45935 | NEUMOCORT HFA | 200 mcg aer.x 200 dosis | Cassará | Vigente |
| 46879 | EXUDROL BUDE | sol.x 20 ml | Lafedar | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Las formas disponibles son sobre todo inhalatorias, nasales, nebulizables y rectales; también hay cápsulas orales de liberación controlada (ENTOCORT). No se identifica una presentación dérmica, por lo que una eventual indicación en eccema atópico requeriría desarrollar una formulación tópica o justificar otra vía.

<!-- review:begin ar-lic-20261201f-budesonide-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las formas disponibles son inhalatorias, nasales, nebulizables y rectales.» Se corrigió la descripción de las formas farmacéuticas (verificación 2026-12-01): la frase se basaba solo en parte de los productos; se contrastó con todos los productos de este principio activo en el listado de medicamentos de PAMI (versión 2026-03 y listado vigente). Las cifras y el estado actuales están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos (datos abiertos; versión 2026-03 y listado vigente)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201f-budesonide-1 -->

<!-- review:begin ar-lf-20261225-budesonide-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Budesonide los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Cassará | 4 |
| Laboratorio | Elea | 3 |
| Laboratorio | AstraZeneca | 3 |
| Laboratorio | Lab Internacion | 2 |
| Laboratorio | Denver Farma | 2 |
| Laboratorio | Pfizer | 2 |
| Laboratorio | otros 4 valor(es) | 4 |
| Marca comercial | SPIROCORT TURBUHALER | 3 |
| Marca comercial | AEROVIAL HFA | 1 |
| Marca comercial | RINO-B 50 | 1 |
| Marca comercial | HYPERSOL B 50 | 1 |
| Marca comercial | NEUMOCORT HFA | 1 |
| Marca comercial | EXUDROL BUDE | 1 |
| Marca comercial | otros 12 valor(es) | 12 |
| Principio activo o asociación | budesonide | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-budesonide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (relaciones fármaco-enfermedad del grafo de conocimiento, no texto del prospecto)**: hipertensión, epilepsia, enfermedad hepática, enfermedad de la vesícula biliar, hiperglucemia, sarampión, insuficiencia cardíaca congestiva, queratitis por herpes simple, hipopituitarismo y otras deficiencias hipofisarias o hipogonadismos hipogonadotrópicos, además de varios trastornos del ciclo de la urea (deficiencia de carbamoil fosfato sintetasa I, hiperargininemia, citrulinemia).
- **Interacciones Farmacológicas**: se registraron 100 interacciones, de las cuales se revisaron 20.
  - **Mayores**: adalimumab y fosamprenavir.
  - **Moderadas** (ejemplos): zidovudina, isotretinoína, ketorolaco, ibuprofeno, nifedipina, etinilestradiol, fluvoxamina, aldesleucina, alemtuzumab, fosinopril.
  - **Menores**: formoterol y salbutamol.
- **Señales de la literatura**: supresión del eje hipotálamo-hipófisis-adrenal con corticosteroides intranasales, posible efecto sobre el crecimiento y el recambio óseo y de colágeno en niños con dermatitis atópica tratados con corticosteroides tópicos, y sensibilización de contacto a corticosteroides, incluida la budesonida.

Para advertencias y precauciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la literatura es indirecta, sin evidencia de eficacia específica de budesonida en eccema atópico (nivel L4). El puntaje alto de TxGNN refleja similitud de clase con corticosteroides ya establecidos para esta enfermedad, por lo que la novedad es baja. Dentro de las predicciones del modelo, bronquitis muestra más respaldo (nivel L2, con ensayos de Fase 2 completados), aunque pequeños y heterogéneos.

**Para avanzar se necesita:**
- Ensayos clínicos controlados de budesonida tópica frente a corticosteroides tópicos estándar en eccema atópico.
- Una formulación dérmica viable, ya que las autorizaciones locales no incluyen vía tópica.
- Datos oficiales de mecanismo de acción, advertencias y contraindicaciones del prospecto de ANMAT.
- Evaluación de seguridad pediátrica (crecimiento, supresión adrenal) y del riesgo de sensibilización de contacto.
- Justificar el valor diferencial frente a las opciones tópicas actuales.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-11-24 | «todas de monofármaco» → también asociaciones con formoterol | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-01 | formas disponibles: también cápsulas orales | Corregido | [PAMI – Listado de precios de medicamentos (datos abiertos; versión 2026-03 y listado vigente)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

