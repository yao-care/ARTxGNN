---
layout: default
title: Diclofenac Sódico
parent: Solo Predicción del Modelo (L5)
nav_order: 140
evidence_level: L5
indication_count: 10
drugbank_id: DB00586
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
last_modified_at: 2026-12-22
description: "Diclofenac Sódico: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Diclofenac Sódico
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

## Diclofenac Sódico: Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)
{: .text-alpha }

## Resumen en Una Frase

Diclofenaco sódico es un antiinflamatorio no esteroideo (AINE) que actúa inhibiendo la ciclooxigenasa. El modelo TxGNN predice que podría ser efectivo para la **hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción. Se trata de una señal puramente computacional, sin sustento clínico.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) |
| Puntaje de Predicción TxGNN | 0.9969 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Diclofenac Sódico (traducción no oficial): «El diclofenaco tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción del diclofenaco, al igual que el de otros AINE, no se comprende por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10991fe6-fafd-49af-9684-83b447c19c67), versión del 2026-06-29; consultado el 2026-12-21). Según la información conocida, el diclofenaco es un AINE que inhibe la COX-1 y la COX-2 y reduce la síntesis de prostaglandinas, con efecto antiinflamatorio y analgésico.

La hipotricosis simple del cuero cabelludo es un trastorno monogénico del folículo piloso, que se manifiesta con una reducción progresiva del cabello. Su origen es genético y no depende de una inflamación mediada por prostaglandinas, por lo que la inhibición de la COX no actúa sobre su patogenia.

**No se identifica un vínculo mecanístico plausible** entre el diclofenaco y esta enfermedad. El puntaje alto del modelo carece de respaldo clínico o bibliográfico y probablemente sea un artefacto de la predicción. No debe interpretarse como una señal de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

El diclofenaco sódico se comercializa en Argentina. Todas las autorizaciones listadas están vigentes y corresponden a productos de un solo principio activo. La lista puede ser parcial: hay al menos 20 autorizaciones. A continuación se muestran 5 de ellas.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 30268 | VESALION | 75 mg comp.x 15 | Siegfried | Vigente |
| 57006 | OXA 75 | comp.rec.x 15 | Beta | Vigente |
| 50302 | METAFLEX 75 CB | cáps.blandas x 15 | Montpellier | Vigente |
| 37442 | OXA 100 | comp.rec.x 30 | Beta | Vigente |
| 2752 | CURINFLAM A.P. | cáps.x 15 | Duncan | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. En los datos compilados no se dispone de advertencias, contraindicaciones ni interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- La predicción se apoya solo en el puntaje del modelo (nivel de evidencia L5). No hay ensayos clínicos ni literatura sobre esta enfermedad, y la inhibición de la COX no tiene relación mecanística plausible con un trastorno monogénico del folículo piloso.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco.
- Evidencia preclínica o clínica que vincule la vía de las prostaglandinas con la biología del folículo piloso en esta enfermedad.
- Revisión de las advertencias y contraindicaciones del prospecto de ANMAT.
- Una justificación biológica independiente antes de considerar cualquier estudio.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10991fe6-fafd-49af-9684-83b447c19c67) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10991fe6-fafd-49af-9684-83b447c19c67) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

