---
layout: default
title: Agomelatina
parent: Solo Predicción del Modelo (L5)
nav_order: 18
evidence_level: L5
indication_count: 7
drugbank_id: DB06594
monitor_inn: "Agomelatine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "neurotic disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type", "Keppen-Lubinsky syndrome"]
last_modified_at: 2026-11-24
description: "Agomelatina: nueva indicación predicha, tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy) (nivel de evidencia L5)."
---

# Agomelatina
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

## Agomelatina: tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy)
{: .text-alpha }

## Resumen en Una Frase

Agomelatina es un fármaco comercializado en Argentina con acción sobre los receptores de melatonina MT1/MT2 y el receptor serotoninérgico 5-HT2C.
El modelo TxGNN predice que podría ser útil para la **tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (3 de 3) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Agomelatina es (traducción no oficial): «Agonista de los receptores de melatonina; antagonista del receptor de serotonina 2c (5-HT2c)». Texto original en inglés: "Melatonin receptor agonist; Serotonin 2c (5-HT2c) receptor antagonist" ([ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, agomelatina actúa como agonista de los receptores de melatonina MT1/MT2 y antagonista del receptor 5-HT2C.

La tortícolis paroxística benigna de la infancia es un trastorno raro, autolimitado, del espectro de la migraña, a menudo asociado a variantes del gen CACNA1A. No se ha establecido un vínculo mecanístico entre la acción de agomelatina y este trastorno; cualquier relación sería especulativa. El puntaje elevado (0,9996) refleja únicamente una predicción basada en el modelo.

Además, el uso en lactantes plantea preocupaciones importantes de seguridad, y no hay datos que respalden su empleo en esta población.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 47653 | VESTIN | 25 mg comp.x 28 | Gador | Vigente |
| 43069 | VALDOXAN | 25 mg comp.x 28 | Servier | Vigente |
| 43068 | VALDOXAN | 25 mg comp.x 14 | Servier | Vigente |

La tabla muestra los 3 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-agomelatina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Agomelatina los datos contienen 3 producto(s): 3 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Servier | 2 |
| Laboratorio | Gador | 1 |
| Marca comercial | VALDOXAN | 2 |
| Marca comercial | VESTIN | 1 |
| Principio activo o asociación | agomelatina | 3 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 3 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-agomelatina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que la respalden, no existe un vínculo mecanístico establecido y el uso en población infantil plantea serias dudas de seguridad.

**Para avanzar se necesita:**
- Obtener datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Descargar y analizar el prospecto de ANMAT para advertencias y contraindicaciones
- Búsqueda de estudios preclínicos o clínicos que vinculen agomelatina con esta condición
- Evaluación específica de seguridad en población pediátrica antes de cualquier consideración adicional

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; versión anterior conservada en el registro) | [ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 3 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

