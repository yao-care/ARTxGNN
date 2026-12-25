---
layout: default
title: Nandrolone
parent: Solo Predicción del Modelo (L5)
nav_order: 198
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Nandrolone: nueva indicación predicha, Enfermedad fibroquística de la mama (nivel de evidencia L5). Indicación original: No disponible en la licencia de ANMAT (texto de indicación vacío). Co…"
monitor_inn: "nandrolone"
drugbank_id: DB13169
predicted_indications: ["breast fibrocystic disease", "benign mammary dysplasia", "blunt duct adenosis of breast", "apocrine adenosis of breast", "fetal erythroblastosis", "breast abscess", "fat necrosis of breast", "lactation disease", "breast adenosis", "renal osteodystrophy"]
---

# Nandrolone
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

## Nandrolona: De Indicación Original No Registrada a Enfermedad Fibroquística de la Mama
{: .text-alpha }

## Resumen en Una Frase

Nandrolona (decanoato de nandrolona; en los datos del listado de medicamentos de PAMI, DECA-DURABOLIN) es un esteroide anabólico-androgénico; estos datos no incluyen un texto de indicación aprobada (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado). El modelo TxGNN predice que podría ser efectiva para la **enfermedad fibroquística de la mama**, pero la evidencia es muy limitada: **0 ensayos clínicos** y **1 publicación** de 1964 que respaldan esta dirección.

<!-- review:begin ar-lic-20261201s-nandrolone-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Nandrolona (decanoato de nandrolona, comercializada en Argentina como DECA-DURABOLIN) es un esteroide anabólico-androgénico; la licencia de ANMAT disponible no incluye un texto de indicación aprobada.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-nandrolone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en la licencia de ANMAT (texto de indicación vacío). Como referencia farmacológica, se usa en anemias refractarias por producción deficiente de glóbulos rojos y en otras situaciones (cáncer de mama, angioedema hereditario, síndrome de Turner, entre otras) |
| Nueva Indicación Predicha | Enfermedad fibroquística de la mama |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información conocida, la nandrolona es un esteroide anabólico-androgénico que actúa sobre el receptor de andrógenos (AR) y tiene efectos antiestrogénicos y antigonadotrópicos. Además, aumenta la producción de eritropoyetina, por lo que se utiliza en anemias refractarias.

Históricamente, los andrógenos se emplearon para contrarrestar la proliferación impulsada por estrógenos en la patología mamaria benigna. Esto ofrece un fundamento mecanístico plausible, pero no verificado, para la enfermedad fibroquística de la mama y sus entidades relacionadas (displasia mamaria benigna, adenosis).

Debe tenerse cautela: el único respaldo es un artículo de 1964 sobre el tratamiento médico de las displasias mamarias, que no es un estudio controlado moderno. El puntaje de 0.999 es una predicción computacional, no una validación clínica. Además, existe riesgo de virilización.

### Otras predicciones del modelo (todas con evidencia débil)

| Enfermedad predicha | Puntaje TxGNN | Nivel de evidencia | Comentario |
|------|------|------|------|
| Displasia mamaria benigna | 0.9983 | L5 | Sinónimo cercano; sin literatura directa |
| Adenosis de conductos romos de mama | 0.9979 | L5 | Subtipo histológico; solo predicción |
| Adenosis apocrina de mama | 0.9979 | L5 | Subtipo histológico; solo predicción |
| Eritroblastosis fetal | 0.9977 | L5 | Ajuste mecanístico débil y riesgo de virilización fetal |
| Absceso mamario | 0.9970 | L5 | Probable artefacto del modelo |
| Necrosis grasa de mama | 0.9970 | L5 | Probable artefacto del modelo |
| Enfermedad de la lactancia | 0.9968 | L5 | Supresión de lactancia conceptualmente posible; indicación imprecisa |
| Adenosis mamaria | 0.9963 | L5 | Mismo artículo de 1964, relevancia incierta |
| Osteodistrofia renal | 0.9954 | L5 | Efecto anabólico óseo plausible; sin datos vinculados; pregunta de investigación |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14150264](https://pubmed.ncbi.nlm.nih.gov/14150264/) | 1964 | Revisión | Revista de la Asociación Médica Argentina | "Displasias mamarias: tratamiento médico". No se dispone de resumen; es un artículo histórico sin datos de un estudio controlado moderno |

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 6181 | DECA-DURABOLIN | 50 mg iny.a.x 1 x 1 ml | Aspen Pharma | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

---

<!-- review:begin ar-lf-20261225-nandrolone-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Nandrolone los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Aspen Pharma | 1 |
| Marca comercial | DECA-DURABOLIN | 1 |
| Principio activo o asociación | nandrolona | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-nandrolone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento TxGNN (PrimeKG) asocia la nandrolona con contraindicación en las siguientes condiciones:
  - Hepáticas y biliares: enfermedad hepática, colestasis (incluida la colestasis intrahepática recurrente benigna y familiar), enfermedad de la vesícula biliar.
  - Cardiovasculares: enfermedad cardíaca, enfermedad cardiovascular, enfermedad coronaria, infarto de miocardio, trombosis coronaria.
  - Próstata: cáncer, neoplasia y carcinoma de próstata, hiperplasia prostática benigna.
  - Renales: insuficiencia renal, uremia, síndrome nefrótico (incluidos el familiar y la nefrosis lipoidea).
  - Metabólicas y del calcio: hipercalcemia (incluida la hipercalcemia humoral de neoplasias malignas), nefrocalcinosis, trastornos del metabolismo del fósforo, diabetes mellitus, cetoacidosis diabética.
  - Hematológicas: hemoglobinopatía.
- **Interacciones farmacológicas**: solo se identificó la interacción farmacológica con el receptor de andrógenos (AR), que es su mecanismo de acción principal; no hay interacciones medicamentosas clínicas con nivel de gravedad registradas.
- **Riesgos señalados en el análisis**: virilización, y efectos cardiovasculares, hepáticos y lipídicos. Es especialmente desfavorable su uso durante el embarazo por el riesgo de virilización fetal.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto aprobado por ANMAT.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto del modelo, pero la única evidencia es un artículo de 1964 sin resumen y no hay ensayos clínicos. Además, el perfil de seguridad (virilización, riesgos hepáticos y cardiovasculares) es desfavorable para una condición benigna como la enfermedad fibroquística de la mama.

**Para avanzar se necesita:**
- Obtener el prospecto de ANMAT para completar la indicación aprobada, las advertencias y las contraindicaciones.
- Completar los datos detallados del mecanismo de acción (MOA).
- Realizar una búsqueda sistemática de literatura moderna y de ensayos clínicos sobre andrógenos en patología mamaria benigna.
- Comparar con las alternativas terapéuticas actuales para la enfermedad fibroquística de la mama y evaluar la relación beneficio-riesgo.
- Explorar por separado la osteodistrofia renal como pregunta de investigación (efectos óseos y sobre la anemia en pacientes en diálisis), con evaluación de seguridad cardiovascular y hepática.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializada como DECA-DURABOLIN» → DECA-DURABOLIN en los datos de PAMI; estado en el resumen rápido | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

