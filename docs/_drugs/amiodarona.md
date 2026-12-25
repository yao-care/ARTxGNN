---
layout: default
title: Amiodarona
parent: Solo Predicción del Modelo (L5)
nav_order: 27
evidence_level: L5
indication_count: 9
drugbank_id: DB01118
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
last_modified_at: 2026-11-24
description: "Amiodarona: nueva indicación predicha, taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia) (nivel de evidencia L5)."
---

# Amiodarona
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

## Amiodarona: taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia)
{: .text-alpha }

## Resumen en Una Frase

Amiodarona es un antiarrítmico de clase III que bloquea múltiples canales iónicos y tiene efecto antagonista beta-adrenérgico.
El modelo TxGNN predice que podría ser efectivo para **taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia)**,
pero actualmente no hay ensayos clínicos registrados y la literatura recopilada (9 publicaciones) consiste en reportes de caso, cohortes y revisiones en los que la amiodarona aparece solo como fármaco de rescate o comparador, sin evidencia directa de eficacia.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amiodarona (traducción no oficial): «La amiodarona se considera un fármaco antiarrítmico de clase III, pero posee características electrofisiológicas de las cuatro clases de Vaughan Williams. Al igual que los fármacos de clase I, la amiodarona bloquea los canales de sodio a frecuencias de estimulación rápidas y, al igual que los fármacos de clase II, la amiodarona ejerce una acción antisimpática no competitiva.» Texto original en inglés: "Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action." ([DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3), versión del 2025-11-05; consultado el 2026-11-19). Según la información conocida, la amiodarona bloquea canales de potasio, sodio y calcio y tiene antagonismo beta-adrenérgico, lo que en principio podría suprimir arritmias ventriculares desencadenadas por catecolaminas.

Sin embargo, esta taquicardia surge de una fuga diastólica de calcio mediada por RYR2/CASQ2, y el tratamiento de referencia son los betabloqueantes junto con flecainida. La plausibilidad mecanística es por lo tanto limitada y el puntaje elevado (0,9978) no está respaldado por datos clínicos.

Aunque algunas publicaciones sobre otras arritmias ventriculares pediátricas describen uso de amiodarona, ninguna estudia directamente esta enfermedad con amiodarona como tratamiento. Por ello el nivel de evidencia se fija en L5, pese a que la clasificación interna previa sugería L4.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Revisión sistemática | Life (Basel) | Características clínicas, genética y desenlaces arrítmicos de pacientes con esta enfermedad en China |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | Cohorte | Reviews in Cardiovascular Medicine | Características clínicas, base genética y costos sanitarios en una ciudad china |
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | Revisión | Expert Opinion on Pharmacotherapy | Avances en el tratamiento farmacológico de arritmias ventriculares |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | Reporte de caso | Frontiers in Cardiovascular Medicine | Resolución con denervación simpática cardíaca derecha tras la izquierda en un adolescente |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | Reporte de caso | PACE | Flecainida suprime las tormentas inducidas por el desfibrilador en un niño de 14 años |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Reporte de caso | Medicine | Diagnóstico retrasado seis años en un niño de 9 años con mutación de RYR2 |
| [30116135](https://pubmed.ncbi.nlm.nih.gov/30116135/) | 2018 | Reporte de caso | Turk Pediatri Arşivi | Paro cardíaco súbito en un niño de 2 años |
| [37852665](https://pubmed.ncbi.nlm.nih.gov/37852665/) | 2023 | Reporte de caso | BMJ Case Reports | Supervivencia de un niño con paro extrahospitalario y taquicardia/fibrilación ventricular recurrente |
| [22218697](https://pubmed.ncbi.nlm.nih.gov/22218697/) | 2012 | Reporte de caso | Anesthesia & Analgesia | Neonato con síndrome de QT largo y arritmias refractarias tratado con lidocaína, esmolol y amiodarona |

<!-- review:begin ar-lt-20261225-amiodarona-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Amiodarona como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00489736](https://clinicaltrials.gov/study/NCT00489736) | Efficacy & Safety of Dronedarone Versus Amiodarone for the Maintenance of Sinus Rhythm in Patients With Atrial Fibrillation | Phase 3 | Completed | 504 | Sanofi-Aventis Administrative Office | 2007-06 – 2008-10 |
| [NCT00993382](https://clinicaltrials.gov/study/NCT00993382) | Dose Ranging Study of Celivarone With Amiodarone as Calibrator for the Prevention of Implantable Cardioverter Defibrillator (ICD) Interventions or Dea… | Phase 2 | Completed | 486 | Investigational Site Number 032002 · Investigational Site Number 032003 · Investigational Site Number 032004 | 2009-09 – 2011-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-amiodarona-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 7639 | ATLANSIL | comp.x 50 | Roemmers | Vigente |
| 37428 | MIODARONA | 200 mg comp.x 40 | Lafedar | Vigente |
| 37427 | MIODARONA | 200 mg comp.x 20 | Lafedar | Vigente |
| 7638 | ATLANSIL | comp.x 20 | Roemmers | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-amiodarona-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Amiodarona los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Roemmers | 2 |
| Laboratorio | Lafedar | 2 |
| Marca comercial | ATLANSIL | 2 |
| Marca comercial | MIODARONA | 2 |
| Principio activo o asociación | amiodarona | 4 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-amiodarona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo ni publicación que estudie directamente la amiodarona en esta enfermedad, y el tratamiento de referencia (betabloqueantes y flecainida) está bien establecido. El puntaje del modelo no se corresponde con datos clínicos.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y comparación mecanística con las terapias actuales
- Estudios que evalúen directamente la amiodarona en esta enfermedad
- Información de seguridad del prospecto (advertencias y contraindicaciones) para el análisis de seguridad inicial

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: «No se identificaron autorizaciones de comercialización vigentes (0 licencias)» | Ya no aparece tras regenerar el informe (2026-11-16: The report was regenerated on 2026-11-16 with new predictions; this sentence is no longer on the page; antes: Corregido (revisado el 2026-11-24; versión anterior conservada en el registro)) | [PAMI – Medicamentos para entidades (datos abiertos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

