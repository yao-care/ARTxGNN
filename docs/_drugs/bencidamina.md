---
layout: default
title: Bencidamina
parent: Solo Predicción del Modelo (L5)
nav_order: 45
evidence_level: L5
indication_count: 1
drugbank_id: DB09084
monitor_inn: "Benzydamine"
predicted_indications: ["benign prostatic hyperplasia (disease)"]
last_modified_at: 2026-11-24
description: "Bencidamina: nueva indicación predicha, hiperplasia prostática benigna (benign prostatic hyperplasia (disease)) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Bencidamina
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

## Bencidamina: hiperplasia prostática benigna (benign prostatic hyperplasia (disease))
{: .text-alpha }

## Resumen en Una Frase

Bencidamina es un antiinflamatorio no esteroideo de acción local, con propiedades analgésicas y anestésicas locales.
El modelo TxGNN predice que podría ser útil para **hiperplasia prostática benigna (benign prostatic hyperplasia (disease))**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hiperplasia prostática benigna (benign prostatic hyperplasia (disease)) |
| Puntaje de Predicción TxGNN | 0.9926 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Bencidamina es (traducción no oficial): «Inhibidor de la ciclooxigenasa». Texto original en inglés: "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL12610 (benzydamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL12610), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la bencidamina actúa localmente como antiinflamatorio: inhibe citocinas proinflamatorias (TNF-alfa e IL-1beta), tiene efecto estabilizador de membrana y una inhibición débil de la síntesis de prostaglandinas.

Una posible vía hacia la hiperplasia prostática benigna sería la modulación de la inflamación prostática crónica, que se considera un factor que contribuye a la progresión de la enfermedad y a los síntomas urinarios bajos. Esto es solo una hipótesis: no hay evidencia clínica ni preclínica recuperada que la respalde.

El puntaje del modelo es muy alto, pero por sí solo no basta para establecer plausibilidad biológica. La predicción debe tratarse como una señal para explorar, no como una conclusión.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 12612 | BUCHEX FORTE | fco.x 200 ml | Laboratorios Be | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-bencidamina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Bencidamina los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Laboratorios Be | 1 |
| Marca comercial | BUCHEX FORTE | 1 |
| Principio activo o asociación | hexetidina+bencidamina | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-bencidamina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo, sin ensayos clínicos, literatura ni mecanismo documentado. No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de ANMAT (advertencias y contraindicaciones), actualmente faltante y bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción (por ejemplo, consultando DrugBank)
- Buscar estudios preclínicos o clínicos que vinculen la bencidamina con la hiperplasia prostática benigna o con la inflamación prostática
- Evaluar la compatibilidad de la vía de administración, dado que el producto local registrado es de otra forma farmacéutica (frasco de 200 ml)

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; versión anterior conservada en el registro) | [ChEMBL CHEMBL12610 (benzydamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL12610) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

