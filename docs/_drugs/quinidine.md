---
layout: default
title: Quinidine
parent: Solo Predicción del Modelo (L5)
nav_order: 221
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Quinidine: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nivel de evidencia L5). Indicación original: Fibrilación auricular y malaria"
monitor_inn: "quinidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Quinidine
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

## Quinidina: De Fibrilación Auricular y Malaria a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Quinidina es un antiarrítmico de clase IA que se utiliza originalmente para el tratamiento de la fibrilación auricular y la malaria.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (NSIAD)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Fibrilación auricular y malaria |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada |
| Puntaje de Predicción TxGNN | 0.9927 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Quinidine (traducción no oficial): «En pacientes con malaria, la quinidina actúa principalmente como esquizonticida intraeritrocitario, con poco efecto sobre los esporozoítos o sobre los parásitos preeritrocitarios. La quinidina es gametocida para Plasmodium vivax y P. malariae, pero no para P. falciparum.» Texto original en inglés: "In patients with malaria, quinidine acts primarily as an intra-erythrocytic schizonticide, with little effect upon sporozites or upon pre-erythrocytic parasites. Quinidine is gametocidal to Plasmodium vivax and P. malariae, but not to P. falciparum." ([DailyMed: quinidine gluconate prescribing information, Golden State Medical Supply](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ad2ad985-cca2-25b5-e053-2995a90a402f), versión del 2024-08-27; consultado el 2026-11-19). Según la información conocida, la quinidina es un antiarrítmico de clase IA (bloqueante de canales de sodio y potasio) con actividad antimalárica. Su eficacia en la fibrilación auricular y la malaria es conocida, pero no existe un vínculo mecanístico establecido con la nueva indicación.

El NSIAD se debe a mutaciones con ganancia de función en el gen del receptor 2 de la arginina vasopresina (AVPR2). Esto produce una activación constitutiva del receptor V2, retención de agua e hiponatremia. No se conoce que la quinidina antagonice el receptor V2 ni que inhiba la señalización posterior de AMPc/acuaporina-2, por lo que no hay una explicación plausible de cómo contrarrestaría esta alteración.

El puntaje elevado de TxGNN (0.9927) es solo una predicción computacional del modelo TxGNN (deep learning), que puede reflejar similitudes aprendidas por el modelo entre enfermedades relacionadas, no evidencia biológica, y no ha sido validado mecanística ni clínicamente. Cualquier vínculo propuesto (por ejemplo, mediante la modulación de canales iónicos en células del túbulo colector) es especulativo.

<!-- review:begin ar-lt-20261225-quinidine-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Quinidine como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00573443](https://clinicaltrials.gov/study/NCT00573443) | Safety and Efficacy of AVP-923 in PBA Patients With ALS or MS | Phase 3 | Completed | 326 | FACENE · IADIN · Hospital Italiano y 8 centro(s) más | 2007-12 – 2009-09 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-quinidine-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 51706 | QUINIDINA | grag.x 20 | Domínguez | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-quinidine-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Quinidine los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Domínguez | 1 |
| Marca comercial | QUINIDINA | 1 |
| Principio activo o asociación | quinidina,sulfato | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-quinidine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no según el prospecto):** síndrome de QT largo (incluida la forma familiar), torsades de pointes, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, deficiencia de potasio, psoriasis y parapsoriasis, trastornos hipotensivos, miastenia gravis (incluida la del adulto) y enfermedades de la unión neuromuscular, bloqueo auriculoventricular, bloqueo cardíaco familiar progresivo, bloqueo de rama izquierda, enfisema pulmonar, disquinesia esofágica, insuficiencia cardíaca e intoxicación digitálica.
- **Interacciones farmacológicas:** se registraron 345 interacciones. Entre las de nivel **mayor** figuran loperamida, claritromicina, ácido picosulfúrico, polietilenglicol 3350 con electrolitos, dolasetrón, eliglustat y palonosetrón. Entre las de nivel moderado figuran famotidina, ranitidina, cimetidina, metformina, aprepitant, ácido acetilsalicílico, bisacodilo, glicopirronio, clorpropamida, citrato de potasio, eluxadolina, glimepirida y trospio.
- **Riesgo específico para la nueva indicación:** la quinidina puede prolongar el intervalo QT y causar proarritmia. Esto es especialmente preocupante en pacientes con hiponatremia crónica, en quienes las alteraciones electrolíticas aumentan aún más el riesgo de arritmias. Además, la enfermedad renal figura entre las contraindicaciones.

Consultar el prospecto para información de seguridad completa, ya que no se dispone del texto oficial de advertencias y contraindicaciones.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre la quinidina y la activación constitutiva del receptor V2. Además, el perfil de seguridad (prolongación del QT, numerosas interacciones, riesgo con hiponatremia) es una barrera importante.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la quinidina y análisis de un posible vínculo con la vía V2/AMPc/acuaporina-2.
- Estudios preclínicos que evalúen un efecto sobre la actividad del receptor V2 mutado.
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones) para completar la evaluación de seguridad.
- Revisión sistemática de la literatura y de registros de ensayos sobre NSIAD.
- Evaluar alternativas terapéuticas existentes y la relación riesgo-beneficio cardiovascular en esta población.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: quinidine gluconate prescribing information, Golden State Medical Supply](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ad2ad985-cca2-25b5-e053-2995a90a402f) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

