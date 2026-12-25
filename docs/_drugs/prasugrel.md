---
layout: default
title: Prasugrel
parent: Solo Predicción del Modelo (L5)
nav_order: 217
evidence_level: L5
indication_count: 9
monitor_inn: "PRASUGREL"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
last_modified_at: 2026-11-24
description: "Prasugrel: nueva indicación predicha, Hipertensión pulmonar (pulmonary hypertension) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 8 (en el listado vigente: 8)"
---

# Prasugrel
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Prasugrel: antiagregante plaquetario inhibidor del receptor P2Y12 → Hipertensión pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumen en Una Frase

Prasugrel es un antiagregante plaquetario que inhibe el receptor P2Y12.
El modelo TxGNN predice que podría ser útil para **hipertensión pulmonar (pulmonary hypertension)**, pero actualmente **no hay ensayos clínicos** y las **2 publicaciones** recuperadas no estudian directamente esta enfermedad, por lo que la predicción carece de respaldo clínico.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipertensión pulmonar (pulmonary hypertension) |
| Puntaje de Predicción TxGNN | 0,9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (8 de 8) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prasugrel (traducción no oficial): «El prasugrel es un inhibidor de la activación y la agregación plaquetarias mediante la unión irreversible de su metabolito activo a la clase P2Y 12 de receptores de ADP en las plaquetas.» Texto original en inglés: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), versión del 2022-09-07; consultado el 2026-11-19). Según la información conocida, prasugrel es un inhibidor del receptor plaquetario P2Y12 que reduce la agregación plaquetaria.

Existe una justificación biológica plausible: la activación plaquetaria y la trombosis in situ participan en el remodelado vascular pulmonar, por lo que bloquear la agregación podría, en teoría, ser relevante en la hipertensión pulmonar.

Sin embargo, las dos publicaciones recuperadas tratan sobre la adherencia al clopidogrel tras un síndrome coronario agudo y sobre la influencia de tratamientos de base en la mortalidad por COVID-19. Ninguna evalúa prasugrel en hipertensión pulmonar. El puntaje alto del modelo, por tanto, no está respaldado por evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Cohorte | Current Medical Research and Opinion | Factores asociados al uso, adherencia y persistencia de clopidogrel en pacientes con síndrome coronario agudo tras intervención coronaria percutánea; no estudia hipertensión pulmonar. |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Cohorte | Kardiologiia | Influencia del tratamiento de base de comorbilidades previo a la infección sobre el riesgo de desenlace letal por COVID-19 (registro ACTIVE); no estudia hipertensión pulmonar. |

<!-- review:begin ar-lt-20261225-prasugrel-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Prasugrel como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |
| [NCT01830543](https://clinicaltrials.gov/study/NCT01830543) | A Study Exploring Two Strategies of Rivaroxaban (JNJ39039039; BAY-59-7939) and One of Oral Vitamin K Antagonist in Patients With Atrial Fibrillation W… | Phase 3 | Completed | 2124 | Bahía Blanca · Buenos Aires · C.a.b.a. y 7 centro(s) más | 2013-05-10 – 2016-07-28 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-prasugrel-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 45310 | TROCAL | 10 mg comp.x 30 | Nova Argentia | Vigente |
| 48863 | FLUIDIN | 10 mg comp.rec.x 28 | Lazar | Vigente |
| 45642 | CORILUM | 10 mg comp.rec.x 30 | Teva Argentina | Vigente |
| 45641 | CORILUM | 5 mg comp.rec.x 30 | Teva Argentina | Vigente |
| 44343 | PROCARDIA | 5 mg comp.x 30 | Roemmers | Vigente |

La tabla muestra 5 de los 8 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Se muestran las autorizaciones principales; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-prasugrel-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las 8 autorizaciones registradas están vigentes; se muestran las 5 principales.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-prasugrel-1 -->

<!-- review:begin ar-lf-20261225-prasugrel-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Prasugrel los datos contienen 8 producto(s): 8 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Lazar | 2 |
| Laboratorio | Teva Argentina | 2 |
| Laboratorio | Roemmers | 2 |
| Laboratorio | Nova Argentia | 1 |
| Laboratorio | Casasco | 1 |
| Marca comercial | FLUIDIN | 2 |
| Marca comercial | CORILUM | 2 |
| Marca comercial | PROCARDIA | 2 |
| Marca comercial | TROCAL | 1 |
| Marca comercial | ENIPRAX | 1 |
| Principio activo o asociación | prasugrel | 8 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 8 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-prasugrel-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas** (100 interacciones registradas; ejemplos):
  - Mayores: deferasirox, ibritumomab tiuxetán.
  - Moderadas: morfina, ácido acetilsalicílico, opio, fenfluramina, dexfenfluramina, sibutramina.
  - Menores: antiácidos y gastroprotectores como famotidina, ranitidina, cimetidina, omeprazol, esomeprazol, lansoprazol, pantoprazol, rabeprazol, bupropión.
- **Enfermedades con relación de contraindicación registrada en los datos compilados** (no proviene del texto del prospecto): insuficiencia hepática, trastornos hipotensivos, enfermedades de la coagulación, accidente cerebrovascular, trastornos cerebrovasculares, infarto cerebral, ataque isquémico transitorio, hemorragia intracraneal, púrpura trombocitopénica, lesiones e insuficiencia vertebrobasilar.

Consultar el prospecto para la información completa de advertencias y contraindicaciones.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ninguna publicación ni ensayo recuperado estudia prasugrel en hipertensión pulmonar, por lo que el nivel de evidencia es L5. El puntaje alto de TxGNN (0,9988) es solo una predicción computacional, y el riesgo hemorrágico de prasugrel exige cautela.

**Para avanzar se necesita:**
- Revisión de literatura preclínica sobre antiagregantes P2Y12 en hipertensión pulmonar (modelos animales, estudios de plaquetas).
- Datos del mecanismo de acción detallados del fármaco.
- Texto del prospecto de ANMAT (advertencias y contraindicaciones) para evaluar la seguridad.
- Evaluación del balance beneficio-riesgo hemorrágico en esta población antes de plantear cualquier estudio clínico.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-01 | «las 8 vigentes» → cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 8 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

