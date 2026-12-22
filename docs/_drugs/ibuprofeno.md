---
layout: default
title: Ibuprofeno
parent: Solo Predicción del Modelo (L5)
nav_order: 215
evidence_level: L5
indication_count: 7
drugbank_id: DB01050
monitor_inn: "Ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-22
description: "Ibuprofeno: nueva indicación predicha, displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (nivel de evidencia L5)."
---

# Ibuprofeno
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Ibuprofeno: displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Resumen en Una Frase

Ibuprofeno es un antiinflamatorio no esteroideo (AINE) que inhibe la ciclooxigenasa y se comercializa en Argentina en múltiples presentaciones.
El modelo TxGNN predice que podría ser efectivo para **displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados para este informe que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ibuprofeno (traducción no oficial): «El ibuprofeno es un fármaco antiinflamatorio no esteroideo (AINE) que posee actividad antiinflamatoria, analgésica y antipirética. Su modo de acción, como el de otros AINE, no se comprende por completo, pero puede estar relacionado con la inhibición de la prostaglandina sintetasa.» Texto original en inglés: "Ibuprofen is a nonsteroidal anti-inflammatory drug (NSAID) that possesses anti-inflammatory, analgesic and antipyretic activity. Its mode of action, like that of other NSAIDs, is not completely understood, but may be related to prostaglandin synthetase inhibition." ([DailyMed: ibuprofen prescribing information, NuCare Pharmaceuticals,Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=141b7964-cce6-74e4-e063-6294a90af746), versión del 2024-03-20; consultado el 2026-12-21). Según la información conocida, el ibuprofeno es un inhibidor no selectivo de COX-1 y COX-2, con efectos antiinflamatorios, analgésicos y antipiréticos por reducción de la síntesis de prostaglandinas.

La displasia acromesomélica tipo Hunter-Thompson es una displasia esquelética genética, habitualmente atribuida a pérdida de función de CDMP1/GDF5, que altera la señalización de BMP durante la condrogénesis. El ibuprofeno no actúa sobre esta vía.

Por lo tanto, no se identifica un vínculo mecanístico creíble. El puntaje alto del modelo (0,9974) es solo una predicción computacional, sin respaldo clínico ni bibliográfico en los datos disponibles. Como máximo, podría especularse un alivio sintomático del dolor, lo cual tampoco está documentado aquí.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

El ibuprofeno figura como comercializado en Argentina. Se registran al menos 20 autorizaciones vigentes de productos de un solo principio activo (la lista puede ser parcial). Ninguna de ellas tiene texto de indicación aprobada en los datos locales. Principales autorizaciones:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 46593 | IBUMAR 600 | 600 mg comp.x 20 | Mar | Vigente |
| 40445 | IBUPROFENO 600 FECOFAR | 600 mg comp.x 10 | Fecofar | Vigente |
| 38942 | IBUTENK | 800 mg comp.x 10 | Biotenk | Vigente |
| 39622 | IBUPIRETAS JR. | comp.mast.x 20 | Pfizer | Vigente |
| 36612 | IBUFABRA | 400 mg comp.x 20 | Fabra | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5): no hay ensayos, publicaciones ni un vínculo mecanístico plausible entre la inhibición de COX y esta displasia genética del esqueleto.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank) y análisis de su relación con la vía GDF5/BMP
- Búsqueda de estudios preclínicos o clínicos que evalúen directamente esta enfermedad
- Obtención del prospecto de ANMAT con advertencias y contraindicaciones
- Revisión por expertos en displasias esqueléticas antes de considerar cualquier estudio

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ibuprofen prescribing information, NuCare Pharmaceuticals,Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=141b7964-cce6-74e4-e063-6294a90af746) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

