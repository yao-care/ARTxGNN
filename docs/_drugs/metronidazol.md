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

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

