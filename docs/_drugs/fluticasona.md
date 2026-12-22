---
layout: default
title: Fluticasona
parent: Solo Predicción del Modelo (L5)
nav_order: 195
evidence_level: L5
indication_count: 3
drugbank_id: DB13867
monitor_inn: "Fluticasone"
predicted_indications: ["migraine disorder", "Prinzmetal angina", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Fluticasona: nueva indicación predicha, trastorno de migraña (migraine disorder) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Fluticasona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Fluticasona: trastorno de migraña (migraine disorder)
{: .text-alpha }

## Resumen en Una Frase

Fluticasona es un corticosteroide de uso intranasal e inhalado, con 20 autorizaciones vigentes en Argentina registradas en los datos compilados para este informe (la lista puede ser parcial).
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña (migraine disorder)**.
La evidencia es mínima: **0 ensayos clínicos** y **1 publicación**, que además trata sobre efectos adversos neuropsiquiátricos y no sobre beneficio terapéutico.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluticasona (traducción no oficial): «El propionato de fluticasona es un corticosteroide trifluorado sintético con actividad antiinflamatoria. Se ha demostrado in vitro que el propionato de fluticasona presenta una afinidad de unión por el receptor de glucocorticoides humano que es 18 veces la de la dexametasona, casi el doble de la del 17-monopropionato de beclometasona (BMP), el metabolito activo del dipropionato de beclometasona, y más de 3 veces la de la budesonida.» Texto original en inglés: "Fluticasone propionate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone propionate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is 18 times that of dexamethasone, almost twice that of beclomethasone-17-monopropionate (BMP), the active metabolite of beclomethasone dipropionate, and over 3 times that of budesonide." ([DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2), versión del 2026-10-23; consultado el 2026-12-21). Según la información conocida, fluticasona es un corticosteroide con actividad antiinflamatoria, administrado por vía nasal o inhalada, y se considera que actúa principalmente de forma local.

Una posible vía de razonamiento es que la neuroinflamación se ha planteado como uno de los factores que contribuyen a la migraña. Sin embargo, esta relación es especulativa: los datos compilados no respaldan un vínculo mecanístico directo entre fluticasona y la migraña.

La única publicación asociada es una revisión sobre alteraciones neuropsiquiátricas con corticosteroides intranasales. Trata de efectos adversos, no de beneficio terapéutico, por lo que no sustenta la predicción. El puntaje del modelo es una predicción computacional que no está corroborada por datos clínicos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [18681087](https://pubmed.ncbi.nlm.nih.gov/18681087/) | 2008 | Revisión | Annals of Allergy, Asthma & Immunology | Revisión de casos notificados a la OMS sobre alteraciones neuropsiquiátricas durante el uso de corticosteroides intranasales. Se centra en efectos adversos, no en eficacia para migraña. |

## Información de Mercado en Argentina

Hay al menos 20 autorizaciones vigentes de fluticasona como único principio activo; la lista puede ser parcial. Principales registros:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 46726 | FLUTICORT | 125 mcg aer.hfa x 120ds. | Cassará | Vigente |
| 32430 | RINISONA | 50mcg spray nasal x120ds | Elea | Vigente |
| 45636 | FLUTICORT | 50 mcg spray nas.x60 ds. | Cassará | Vigente |
| 47576 | BRONQUILAIR NASAL | spray nasal x 120 ds. | Lab Internacion | Vigente |
| 12997 | FLIXONASE ACUOSO NASAL | inh.dosis x 120 | GlaxoSmithKline | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo. No hay ensayos clínicos ni estudios que evalúen fluticasona en migraña, y la única publicación vinculada describe efectos adversos neuropsiquiátricos. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank)
- Advertencias y contraindicaciones del prospecto de ANMAT, necesarias para cualquier revisión de seguridad
- Estudios preclínicos o clínicos que evalúen directamente fluticasona en migraña
- Evaluación de la compatibilidad de la vía de administración (nasal/inhalada) con la nueva indicación

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

