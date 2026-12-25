---
layout: default
title: Doxilamina
parent: Solo Predicción del Modelo (L5)
nav_order: 148
evidence_level: L5
indication_count: 1
drugbank_id: DB00366
monitor_inn: "Doxylamine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Doxilamina: nueva indicación predicha, enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 4 (en el listado vigente: 4)"
---

# Doxilamina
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

## Doxilamina: enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Doxilamina es un antihistamínico H1 de primera generación (etanolamina) con marcada actividad anticolinérgica, comercializado en Argentina.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal (nasal cavity disease)**, pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9936 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Doxilamina es (traducción no oficial): «Antagonista del receptor H1 de histamina». Texto original en inglés: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392), CC BY-SA 3.0; consultado el 2026-12-01). Según lo conocido de su clase, es un antihistamínico H1 de primera generación (etanolamina) con actividad anticolinérgica marcada.

Mecanísticamente, el bloqueo de los receptores H1 en la mucosa nasal podría reducir la rinorrea, los estornudos, el prurito y la congestión mediados por histamina, como ocurre en la rinitis alérgica. Su efecto anticolinérgico podría además disminuir las secreciones nasales, por ejemplo en la rinorrea asociada al resfriado común.

Esta justificación se infiere solo de las propiedades de la clase del fármaco. El puntaje alto es una predicción computacional sin respaldo de estudios en los datos disponibles, y probablemente refleja la asociación conocida entre antihistamínicos y enfermedad alérgica de vías aéreas superiores, por lo que podría representar un uso ya existente más que una señal novedosa de reposicionamiento. La sedación, los efectos adversos anticolinérgicos y la disponibilidad de antihistamínicos de segunda generación no sedantes y corticoides intranasales limitan su atractivo para este uso.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 51937 | TONVAL | 10/10 mg cáps.x 30 | Craveri | Vigente |
| 39716 | EPIDAC | cáps.x 24 | Eurolab | Vigente |
| 54367 | DETIXOL | cáps.x 30 | Casasco | Vigente |
| 52593 | TUERIS | cáps.x 24 | Megalabs Argent | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-doxilamina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Doxilamina los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Craveri | 1 |
| Laboratorio | Eurolab | 1 |
| Laboratorio | Casasco | 1 |
| Laboratorio | Megalabs Argent | 1 |
| Marca comercial | TONVAL | 1 |
| Marca comercial | EPIDAC | 1 |
| Marca comercial | DETIXOL | 1 |
| Marca comercial | TUERIS | 1 |
| Principio activo o asociación | doxilamina+piridoxina | 4 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-doxilamina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que estudien directamente la enfermedad de la cavidad nasal. Además, existen alternativas establecidas con mejor perfil de tolerabilidad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones), actualmente un vacío bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión de literatura y ensayos específicos sobre doxilamina en enfermedades nasales
- Comparación frente a antihistamínicos de segunda generación y corticoides intranasales
- Evaluación de compatibilidad de vía de administración y similitud con la indicación original

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-12-01; versión anterior conservada en el registro) | [ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

