---
layout: default
title: Biotina
parent: Solo Predicción del Modelo (L5)
nav_order: 55
evidence_level: L5
indication_count: 2
drugbank_id: DB00121
monitor_inn: "Biotin"
predicted_indications: ["dyspepsia", "gastroparesis (disease)"]
last_modified_at: 2026-11-24
description: "Biotina: nueva indicación predicha, dispepsia (dyspepsia) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Biotina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Biotina: dispepsia (dyspepsia)
{: .text-alpha }

## Resumen en Una Frase

Biotina es una vitamina del complejo B que actúa como cofactor de enzimas carboxilasas del metabolismo.
El modelo TxGNN predice que podría ser efectivo para **dispepsia (dyspepsia)**, pero actualmente **no hay ensayos clínicos** y la literatura recopilada **no estudia directamente** esta indicación (6 publicaciones, todas indirectas).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | dispepsia (dyspepsia) |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este fármaco. Según la información conocida, la biotina es cofactor de carboxilasas que participan en el metabolismo de ácidos grasos, glucosa y aminoácidos.

No existe un mecanismo establecido que vincule la biotina con la dispepsia. La deficiencia de biotina puede causar síntomas gastrointestinales (como anorexia y náuseas), pero ese efecto corresponde a la corrección de una carencia y no a un efecto terapéutico sobre la dispepsia funcional.

Por ello, el puntaje elevado (0,9943) es solo una predicción computacional, sin respaldo de datos clínicos. La plausibilidad mecanística es baja y requiere validación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna de las publicaciones estudia directamente el efecto de la biotina en la dispepsia.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15863846](https://pubmed.ncbi.nlm.nih.gov/15863846/) | 2005 | Reporte de caso | The Journal of Dermatology | Lactante de 5 meses con deficiencia de biotina (alopecia y dermatitis) alimentado solo con fórmula de aminoácidos tras un diagnóstico neonatal de dispepsia; la deficiencia fue consecuencia de la dieta, no un tratamiento. |
| [21695955](https://pubmed.ncbi.nlm.nih.gov/21695955/) | 2011 | Revisión | Eksperimental'naia i klinicheskaia gastroenterologiia | Suplemento con inulina, oligofructosa, vitaminas (incluida biotina) y minerales para corregir la microbiota intestinal en pacientes con patología bronquopulmonar tras antibióticos. |
| [25110039](https://pubmed.ncbi.nlm.nih.gov/25110039/) | 2014 | Cohorte | International Journal of Molecular Medicine | Células endocrinas del antro gástrico en pacientes con síndrome de intestino irritable; no evalúa biotina. |
| [24891930](https://pubmed.ncbi.nlm.nih.gov/24891930/) | 2014 | Cohorte | World Journal of Gastrointestinal Endoscopy | Células endocrinas de la mucosa oxíntica en síndrome de intestino irritable; no evalúa biotina. |
| [11304845](https://pubmed.ncbi.nlm.nih.gov/11304845/) | 2001 | Cohorte | Journal of Clinical Pathology | Interleucina 10 en gastritis asociada a *H. pylori*; no evalúa biotina. |
| [10354275](https://pubmed.ncbi.nlm.nih.gov/10354275/) | 1999 | Cohorte | Kidney International | Linfocitos T de intestino delgado en nefropatía por IgA; no evalúa biotina. |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 25889 | BIOTIN-A | 5 mg comp.x 30 | Megalabs Argent | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-biotina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Biotina los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Megalabs Argent | 1 |
| Marca comercial | BIOTIN-A | 1 |
| Principio activo o asociación | biotina | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-biotina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo: no hay ensayos clínicos ni estudios que evalúen la biotina en dispepsia, y no hay un mecanismo plausible establecido. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la biotina y su posible relación con la función gástrica
- Estudios clínicos o preclínicos que evalúen directamente biotina en dispepsia
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)
- Evaluación de la ruta de administración y dosis para esta posible indicación

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

