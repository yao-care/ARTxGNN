---
layout: default
title: Metronidazol
parent: Solo Predicción del Modelo (L5)
nav_order: 253
evidence_level: L5
indication_count: 10
drugbank_id: DB00916
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
last_modified_at: 2026-11-24
description: "Metronidazol: nueva indicación predicha, neumocistosis (pneumocystosis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Metronidazol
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

## Metronidazol: neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Metronidazol es un antimicrobiano de la familia de los nitroimidazoles, comercializado en Argentina en múltiples formas farmacéuticas (orales, vaginales y tópicas).
El modelo TxGNN predice que podría ser efectivo para **neumocistosis (pneumocystosis)**, pero **no hay ensayos clínicos** y solo hay **10 publicaciones** de carácter general (revisiones y reportes de caso), ninguna de las cuales demuestra eficacia de metronidazol en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metronidazol (traducción no oficial): «El metronidazol, un nitroimidazol, ejerce efectos antibacterianos en un entorno anaerobio contra la mayoría de los anaerobios obligados. Una vez que el metronidazol ingresa en el microorganismo por difusión pasiva y se activa en el citoplasma de las bacterias anaerobias sensibles, se reduce; este proceso incluye donantes intracelulares de transporte de electrones, como la ferredoxina, y la transferencia de un electrón al grupo nitro del metronidazol, lo que conduce a la formación de un radical libre nitroso de vida corta.» Texto original en inglés: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), versión del 2026-11-02; consultado el 2026-11-19). Por conocimiento general, metronidazol es un profármaco nitroimidazólico que requiere reducción anaeróbica para activarse, por lo que actúa sobre bacterias anaerobias y protozoos.

*Pneumocystis jirovecii* es un hongo y no posee la vía de activación por nitrorreductasa anaeróbica de la que depende metronidazol. Por ello, el mecanismo conocido del fármaco no es aplicable a esta enfermedad, y no se identifica un vínculo mecanístico plausible.

El puntaje alto (0,9999) probablemente refleja una proximidad en el modelo con clases de fármacos antiprotozoarios y antiinfecciosos y con la coocurrencia de infecciones oportunistas asociadas al VIH. Debe interpretarse solo como una señal computacional, no como evidencia de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna publicación estudia directamente metronidazol en neumocistosis. Se listan las 10 publicaciones recuperadas:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisión | American Family Physician | Antiparasitarios de elección; metronidazol para amebiasis y tricomoniasis, y trimetoprima-sulfametoxazol para neumonía por *Pneumocystis* |
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Revisión | Mayo Clinic Proceedings | Panorama de agentes antiparasitarios, resistencia y toxicidad |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Revisión | Clinical Pharmacokinetics | Justificación farmacocinética de la terapia antiprotozoaria |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Revisión | Topics in Antiviral Medicine | Infecciones oportunistas asociadas al VIH que siguen siendo relevantes |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Revisión | Reviews of Infectious Diseases | Crítica de ensayos de profilaxis antimicrobiana |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisión | Clinical Pharmacy | Tratamiento de complicaciones infecciosas del SIDA; la neumonía por *P. carinii* es la más frecuente |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | Reporte de caso | Am Rev Respir Dis | Neumonía por *P. carinii* y citomegalovirus en un adulto previamente sano tratado antes con metronidazol y tetraciclina |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | Reporte de caso | Kansenshogaku Zasshi | Dos pacientes con SIDA; amebiasis tratada con metronidazol y neumonía por *P. carinii* como complicación aparte |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | Reporte de caso | J Formos Med Assoc | Perforación de colon por citomegalovirus y colitis amebiana en un paciente con SIDA |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | Reporte de caso | J Med Case Reports | Absceso cerebeloso por *Streptococcus intermedius* como primera manifestación de sarcoidosis |

<!-- review:begin ar-lt-20261225-metronidazol-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Metronidazol como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00195351](https://clinicaltrials.gov/study/NCT00195351) | Study Comparing Tigecycline Versus Ceftriaxone Sodium Plus Metronidazole in Complicated Intra-abdominal Infection | Phase 4 | Completed | 467 | Buenos Aires | 2005-09 – 2008-02 |
| [NCT01445678](https://clinicaltrials.gov/study/NCT01445678) | Study Comparing the Safety and Efficacy of Intravenous CXA-201 and Intravenous Meropenem in Complicated Intraabdominal Infections | Phase 3 | Completed | 494 | Ciudadelo-Buenos Aires · General Rodriguez · La Plata y 9 centro(s) más | 2011-12-23 – 2013-10-15 |
| [NCT01499290](https://clinicaltrials.gov/study/NCT01499290) | Compare Ceftazidime-Avibactam + Metronidazole Versus Meropenem for Hospitalized Adults With Complicated Intra-Abdominal Infections | Phase 3 | Completed | 493 | Research Site | 2012-03 – 2014-04 |
| [NCT01644643](https://clinicaltrials.gov/study/NCT01644643) | Ceftazidime-Avibactam for the Treatment of Infections Due to Ceftazidime Resistant Pathogens | Phase 3 | Completed | 345 | Research Site | 2013-01 – 2014-09 |
| [NCT01147640](https://clinicaltrials.gov/study/NCT01147640) | Safety and Efficacy Study to Compare IV CXA 101/Tazobactam and Metronidazole With Meropenem in Complicated Intraabdominal Infections | Phase 2 | Completed | 122 | Hospital San Martín · Sanatorio Guemes · Hospital Nuestra Señora de la Misericordia y 3 centro(s) más | 2010-06-25 – 2011-03-25 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 5 registros; la tabla muestra 5, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-metronidazol-1 -->

## Información de Mercado en Argentina

Metronidazol figura como comercializado, con al menos 20 autorizaciones vigentes (el listado puede ser parcial). Principales autorizaciones:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 38357 | METRAL | 1% cr.x 30 g | Cassará | Vigente |
| 14653 | METRONIDAZOL FABRA | 500 mg comp.x 20 | Fabra | Vigente |
| 46537 | ROZEX | 0.75% gel x 30 g | Galderma | Vigente |
| 7063 | FLAGYL | 500 mg comp.x 20 | PharmaDorf | Vigente |
| 37913 | COLPOFILIN | 500 mg comp.x 10 | Lazar | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-metronidazol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Metronidazol los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Galderma | 3 |
| Laboratorio | Fabra | 2 |
| Laboratorio | PharmaDorf | 2 |
| Laboratorio | Lazar | 2 |
| Laboratorio | Omega | 2 |
| Laboratorio | Pharmatrix | 2 |
| Laboratorio | otros 7 valor(es) | 7 |
| Marca comercial | ROZEX | 3 |
| Marca comercial | METRONIDAZOL FABRA | 2 |
| Marca comercial | FLAGYL | 2 |
| Marca comercial | COLPOFILIN | 2 |
| Marca comercial | NALOX | 2 |
| Marca comercial | METRAL | 1 |
| Marca comercial | otros 8 valor(es) | 8 |
| Principio activo o asociación | metronidazol | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-metronidazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen metronidazol en neumocistosis, el agente causal es un hongo sin la vía anaeróbica de la que depende el fármaco, y la literatura recuperada es general o de casos aislados. El puntaje alto del modelo no basta para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción que justifiquen un vínculo con *Pneumocystis*
- Estudios preclínicos in vitro o en modelos animales que muestren actividad frente a *Pneumocystis*
- Prospecto con advertencias y contraindicaciones de ANMAT para el análisis de seguridad
- Comparación con el tratamiento estándar (trimetoprima-sulfametoxazol) antes de considerar cualquier estudio clínico

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 5 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

