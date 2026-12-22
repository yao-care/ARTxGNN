---
layout: default
title: Rivaroxabán
parent: Solo Predicción del Modelo (L5)
nav_order: 345
evidence_level: L5
indication_count: 4
drugbank_id: DB06228
monitor_inn: "Rivaroxaban"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-12-22
description: "Rivaroxabán: nueva indicación predicha, artritis reumatoide (rheumatoid arthritis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Rivaroxabán
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Rivaroxabán: artritis reumatoide (rheumatoid arthritis)
{: .text-alpha }

## Resumen en Una Frase

Rivaroxabán es un anticoagulante oral que actúa inhibiendo el factor Xa y que se comercializa en Argentina bajo múltiples marcas.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide (rheumatoid arthritis)**, pero actualmente **no hay ensayos clínicos** y la literatura recuperada **no estudia directamente** el uso de rivaroxabán en esta enfermedad, por lo que la predicción se basa solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | artritis reumatoide (rheumatoid arthritis) |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rivaroxabán (traducción no oficial): «XARELTO es un inhibidor selectivo del FXa. No requiere un cofactor (como la antitrombina III) para su actividad. El rivaroxabán inhibe el FXa libre y la actividad de la protrombinasa. El rivaroxabán no tiene un efecto directo sobre la agregación plaquetaria, pero inhibe indirectamente la agregación plaquetaria inducida por la trombina.» Texto original en inglés: "XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Xarelto (rivaroxaban) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d0e105f6-28f3-45ee-83bd-7d458835242b), versión del 2026-12-04; consultado el 2026-12-21). Según la información conocida, rivaroxabán es un inhibidor directo del factor Xa de la coagulación, y mecanísticamente podría ser aplicable a la artritis reumatoide solo a nivel de hipótesis.

La artritis reumatoide cursa con inflamación crónica, un estado protrombótico y mayor generación de trombina. La inhibición del factor Xa podría, en teoría, modular la interacción entre coagulación e inflamación (incluida la señalización por receptores PAR). Cualquier beneficio probablemente se limitaría a reducir el riesgo tromboembólico y no a modificar la enfermedad.

Ninguno de los estudios recuperados evalúa rivaroxabán en artritis reumatoide. Por eso, el puntaje alto del modelo debe interpretarse como una señal computacional, no como evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Revisión | JAMA | Revisión sobre diagnóstico y tratamiento del tromboembolismo venoso de miembros inferiores; no evalúa artritis reumatoide |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Revisión | La Revue de médecine interne | Ensayo de generación de trombina en enfermedades autoinmunes e hipercoagulabilidad |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohorte | PloS one | Adherencia a rivaroxabán frente a apixabán en fibrilación auricular no valvular |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Reporte de caso | Cureus | Infarto cerebral tromboembólico perioperatorio en una paciente con artritis reumatoide y fibrilación auricular bajo anticoagulación |

## Información de Mercado en Argentina

Hay al menos 20 autorizaciones vigentes de productos con rivaroxabán como único principio activo (la lista puede ser parcial). Principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 58804 | ANTITROM | 10 mg x 30 comp.rec. | Lazar | Vigente |
| 60515 | LIXATROM | 15 mg comp.rec.x 30 | Laboratorios Be | Vigente |
| 57661 | REMEXAL | 15 mg comp.rec.x 30 | Casasco | Vigente |
| 59963 | ABAXON | 10 mg x 30 comp.rec. | Roemmers | Vigente |
| 59785 | RIVAREX | 15 mg comp.rec. x 30 | Everex | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen rivaroxabán en artritis reumatoide; la predicción del modelo (nivel L5) no tiene respaldo clínico y el posible beneficio se limitaría a la reducción del riesgo tromboembólico.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de la hipótesis coagulación-inflamación en artritis reumatoide
- Estudios preclínicos o clínicos que evalúen directamente rivaroxabán en artritis reumatoide
- Advertencias, contraindicaciones e interacciones del prospecto de ANMAT para el análisis de seguridad
- Evaluación del riesgo hemorrágico en pacientes con artritis reumatoide que usan corticoides o antiinflamatorios

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xarelto (rivaroxaban) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d0e105f6-28f3-45ee-83bd-7d458835242b) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xarelto (rivaroxaban) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d0e105f6-28f3-45ee-83bd-7d458835242b) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

