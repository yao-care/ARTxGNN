---
layout: default
title: Febuxostat
parent: Evidencia Moderada (L3-L4)
nav_order: 141
evidence_level: L4
indication_count: 3
last_modified_at: 2026-11-24
description: "Febuxostat: nueva indicación predicha, Hipouricemia renal (nivel de evidencia L4). Indicación original: Hiperuricemia (según la base de conocimiento del modelo"
monitor_inn: "FEBUXOSTAT"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
---

# Febuxostat
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Febuxostat: De Hiperuricemia a Hipouricemia Renal
{: .text-alpha }

## Resumen en Una Frase

Febuxostat es un inhibidor selectivo no purínico de la xantina oxidasa, utilizado originalmente para el tratamiento de la hiperuricemia.
El modelo TxGNN predice que podría ser efectivo para **hipouricemia renal**, pero la evidencia es muy limitada: **1 ensayo clínico** de relevancia baja y **2 publicaciones** (revisiones), sin estudios que demuestren eficacia directa.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hiperuricemia (según la base de conocimiento del modelo; los textos de indicación de las autorizaciones locales no están disponibles) |
| Nueva Indicación Predicha | Hipouricemia renal |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Febuxostat (traducción no oficial): «ULORIC, un inhibidor de la xantina oxidasa, logra su efecto terapéutico al disminuir el ácido úrico sérico. No se espera que ULORIC inhiba otras enzimas implicadas en la síntesis y el metabolismo de las purinas y las pirimidinas a concentraciones terapéuticas.» Texto original en inglés: "ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations." ([DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd), versión del 2025-12-24; consultado el 2026-11-19). Según la información conocida, febuxostat es un inhibidor selectivo no purínico de la xantina oxidasa que reduce la producción de ácido úrico, y su eficacia en la hiperuricemia está comprobada.

Sin embargo, la hipouricemia renal es una condición en la que el ácido úrico sérico ya es bajo por una reabsorción renal deficiente de urato (por ejemplo, pérdida de función de URAT1/SLC22A12 o GLUT9). Reducir aún más el urato es mecanísticamente contraintuitivo y no ofrece una justificación terapéutica para la enfermedad en sí.

El único vínculo plausible es indirecto: se ha planteado que los inhibidores de la xantina oxidorreductasa podrían ayudar a prevenir la lesión renal aguda inducida por ejercicio asociada a la hipouricemia renal (PMID 36754409), donde la sobrecarga de urato urinario sería el motor del daño. Es un concepto profiláctico, no un tratamiento de la hipouricemia. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una señal terapéutica real.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Fase 4 | Desconocido | 100 | Estudio prospectivo controlado sobre el efecto del control del ácido úrico en la recurrencia de cálculos y la función renal en pacientes con litiasis e hiperuricemia. Relevancia baja: probablemente corresponde a hiperuricemia convencional y no a hipouricemia renal; requiere verificación manual. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Revisión | Clinical Rheumatology | Actualización sobre hipouricemia (urato sérico < 2 mg/dL) para el reumatólogo, con su etiología y abordaje. |
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | Revisión (reporte de caso según el contenido) | Internal Medicine | Futbolista de 16 años con hipouricemia renal familiar (mutaciones en URAT1) y lesión renal aguda recurrente inducida por ejercicio; se plantea el uso de inhibidores de xantina oxidorreductasa no purínicos como profilaxis. |

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 47762 | DUTRINOL | 80 mg comp.x 30 | Teva Argentina | Vigente |
| 46249 | FEBUXTAT | 80 mg comp.ran.x 30 | Ariston | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

---

<!-- review:begin ar-lf-20261225-febuxostat-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Febuxostat los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Teva Argentina | 1 |
| Laboratorio | Ariston | 1 |
| Marca comercial | DUTRINOL | 1 |
| Marca comercial | FEBUXTAT | 1 |
| Principio activo o asociación | febuxostat | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-febuxostat-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según la base de conocimiento del modelo (no es texto de prospecto)**: accidente cerebrovascular, trastornos cerebrovasculares, infarto cerebral, infarto de miocardio, trombosis coronaria y hemoglobinopatía.
- **Interacciones Farmacológicas** (22 registradas en total; se listan las de mayor gravedad):
  - **Mayores**: mercaptopurina, azatioprina, leflunomida, teriflunomida.
  - **Moderadas** (selección): teofilina, aminofilina, difilina, oxtrifilina, metotrexato, naltrexona, tioguanina, epirrubicina, clofarabina, trabectedina, asparaginasa, pegaspargasa, brentuximab vedotina, interferón beta-1a/1b y peginterferón beta-1a.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe una justificación mecanística directa para reducir aún más el ácido úrico en la hipouricemia renal, y la evidencia se limita a un ensayo de baja relevancia y a literatura de revisión/caso. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una señal terapéutica real.

**Para avanzar se necesita:**
- Verificar manualmente el ensayo NCT04398251 en ClinicalTrials.gov para confirmar su relación con la hipouricemia renal.
- Definir si la hipótesis útil es la profilaxis de la lesión renal aguda inducida por ejercicio (y no el tratamiento de la hipouricemia), con estudios clínicos específicos.
- Obtener los datos del mecanismo de acción y las advertencias/contraindicaciones del prospecto de ANMAT.
- Considerar que las otras dos indicaciones predichas (deficiencia parcial de HPRT y síndrome de Lesch-Nyhan) tienen un fundamento mecanístico más sólido para el control de la hiperuricemia, aunque con evidencia limitada a reportes de casos, y podrían priorizarse como preguntas de investigación.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

