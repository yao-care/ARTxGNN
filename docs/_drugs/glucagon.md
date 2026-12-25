---
layout: default
title: Glucagon
parent: Solo Predicción del Modelo (L5)
nav_order: 154
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "GLUCAGON"
predicted_indications: ["irritable bowel syndrome"]
description: "Glucagon: nueva indicación predicha, Síndrome del intestino irritable (irritable bowel syndrome) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Glucagon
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

## Glucagon: Síndrome del intestino irritable (irritable bowel syndrome)
{: .text-alpha }

## Resumen en Una Frase

Glucagón es un péptido derivado del proglucagón; en los datos del listado de medicamentos de PAMI su producto es GLUCAGEN HYPOKIT. El modelo TxGNN predice que podría ser útil para el **síndrome del intestino irritable (irritable bowel syndrome)**, pero ningún estudio evaluó el glucagón en esta enfermedad: los **2 ensayos clínicos** y las publicaciones disponibles se refieren a GLP-1 y sus análogos, que son fármacos distintos. Por eso el nivel de evidencia es L5.

<!-- review:begin ar-lic-20261201s-glucagon-2 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Glucagón es un péptido derivado del proglucagón que se comercializa en Argentina.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-glucagon-2 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome del intestino irritable (irritable bowel syndrome) |
| Puntaje de Predicción TxGNN | 0.9924 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Glucagon (traducción no oficial): «El glucagón aumenta la concentración de glucosa en sangre mediante la activación de los receptores hepáticos de glucagón, lo que estimula la degradación del glucógeno y la liberación de glucosa desde el hígado. Las reservas hepáticas de glucógeno son necesarias para que el glucagón produzca un efecto antihipoglucemiante.» Texto original en inglés: "Glucagon increases blood glucose concentration by activating hepatic glucagon receptors, thereby stimulating glycogen breakdown and release of glucose from the liver. Hepatic stores of glycogen are necessary for glucagon to produce an antihypoglycemic effect." ([DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84), versión del 2020-09-16; consultado el 2026-11-19). Se sabe que es un péptido derivado del proglucagón, igual que el GLP-1, y que ambos actúan sobre receptores acoplados a proteína G de clase B relacionados.

El glucagón tiene un efecto antiespasmódico conocido sobre el músculo liso, que se utiliza en radiología y endoscopia digestiva. Esto sugiere un vínculo plausible, aunque indirecto, con síntomas del síndrome del intestino irritable como los calambres y la alteración de la motilidad.

Los estudios disponibles evalúan GLP-1 y análogos (por ejemplo ROSE-010), que inhiben la motilidad gastrointestinal y podrían reducir el dolor visceral. Ningún estudio probó el glucagón en esta enfermedad. El puntaje de 0,9924 es una predicción computacional y no constituye evidencia clínica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01056107](https://clinicaltrials.gov/study/NCT01056107) | Fase 1/2 | Completado | 52 | ROSE-010 (análogo de GLP-1) sobre la función motora gastrointestinal en mujeres con SII con predominio de estreñimiento. No evalúa glucagón. |
| [NCT02731664](https://clinicaltrials.gov/study/NCT02731664) | Fase 1 | Completado | 12 | GLP-1 nativo frente a ROSE-010 sobre la motilidad antro-duodeno-yeyunal en voluntarios. No evalúa glucagón ni pacientes con SII. |

## Evidencia de Literatura

Las publicaciones se refieren a GLP-1 y sus agonistas, no al glucagón.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40134805](https://pubmed.ncbi.nlm.nih.gov/40134805/) | 2025 | Revisión sistemática y metaanálisis | Frontiers in Endocrinology | Mejoría del SII con agonistas del receptor de GLP-1; GLP-1 y ROSE-010 reducen la motilidad gastrointestinal. |
| [38997662](https://pubmed.ncbi.nlm.nih.gov/38997662/) | 2024 | Revisión sistemática | The Journal of Headache and Pain | Papel de los agonistas de GLP-1 en cefalea y trastornos dolorosos. |
| [35234561](https://pubmed.ncbi.nlm.nih.gov/35234561/) | 2022 | Análisis exploratorio | Scandinavian Journal of Gastroenterology | Alivio del dolor con ROSE-010 en SII según características de los pacientes. |
| [40697433](https://pubmed.ncbi.nlm.nih.gov/40697433/) | 2025 | Cohorte | Annals of Gastroenterology | Patrones de prescripción y suspensión de agonistas de GLP-1 en pacientes con SII. |
| [30444291](https://pubmed.ncbi.nlm.nih.gov/30444291/) | 2019 | Revisión | Experimental Physiology | Posible papel de GLP-1 en la fisiopatología del SII. |
| [25427821](https://pubmed.ncbi.nlm.nih.gov/25427821/) | 2015 | Revisión | Advances in Experimental Medicine and Biology | GLP-1 en aerosol para diabetes y SII. |
| [26765585](https://pubmed.ncbi.nlm.nih.gov/26765585/) | 2016 | Revisión | Expert Opinion on Investigational Drugs | Fármacos en investigación para el SII con predominio de estreñimiento. |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 27440 | GLUCAGEN HYPOKIT | 1mg f.a.x1+disolv.jga.pr | Novo Nordisk | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

El estado actual del producto está en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-glucagon-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «El producto figura como vigente (1 autorización válida, ninguna cancelada).» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-glucagon-1 -->

<!-- review:begin ar-lf-20261225-glucagon-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Glucagon los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Novo Nordisk | 1 |
| Marca comercial | GLUCAGEN HYPOKIT | 1 |
| Principio activo o asociación | glucagon | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-glucagon-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas:** se identificaron 25 interacciones, todas de nivel menor. Entre las principales figuran warfarina y varios betabloqueantes (acebutolol, atenolol, bisoprolol, carvedilol, metoprolol, propranolol, entre otros).

No hay advertencias ni contraindicaciones disponibles en los datos compilados; consultar el prospecto para esa información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio evaluó el glucagón en el síndrome del intestino irritable; la evidencia proviene de GLP-1 y análogos, que son fármacos distintos. El nivel de evidencia es L5 y el puntaje de 0,9924 es solo una predicción computacional.

**Para avanzar se necesita:**
- Estudios que evalúen glucagón directamente en pacientes con síndrome del intestino irritable
- Datos del mecanismo de acción del glucagón
- Advertencias y contraindicaciones del prospecto de ANMAT
- Evaluación de la compatibilidad de la vía de administración con el uso propuesto

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84) |
| 2026-12-01 | «vigente, 1 válida, ninguna cancelada» → estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-01 | «se comercializa en Argentina» → GLUCAGEN HYPOKIT en los datos de PAMI | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

