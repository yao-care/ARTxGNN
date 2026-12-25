---
layout: default
title: Clenbuterol
parent: Solo Predicción del Modelo (L5)
nav_order: 109
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Clenbuterol: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "CLENBUTEROL"
drugbank_id: DB01407
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Clenbuterol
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

## Clenbuterol: De Indicación Original No Especificada a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Clenbuterol es un agonista selectivo de los receptores beta-2 adrenérgicos con productos en los datos del listado de medicamentos de PAMI, aunque los datos compilados no incluyen el texto de su indicación aprobada (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado).
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción computacional.

<!-- review:begin ar-lic-20261201s-clenbuterol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Clenbuterol es un agonista selectivo de los receptores beta-2 adrenérgicos, comercializado en Argentina con 5 autorizaciones vigentes, aunque los datos compilados no incluyen el texto de su indicación aprobada.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-clenbuterol-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9919 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (5 de 5) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

No se dispone de datos detallados sobre el mecanismo de acción en la información compilada. Según el conocimiento farmacológico general, clenbuterol es un agonista selectivo de los receptores beta-2 adrenérgicos. En Argentina se comercializa en productos como BRONQ C y OXIBRON, en jarabe, comprimidos y gotas, lo que sugiere un uso respiratorio (broncodilatador). Este uso no está confirmado por los textos de indicación y debe verificarse en el prospecto.

La señalización adrenérgica modula el tono vascular cerebral, y los betabloqueantes (por ejemplo, propranolol) son un tratamiento profiláctico establecido de la migraña. Esto indica que la vía adrenérgica es biológicamente relevante para la migraña.

Sin embargo, un agonista beta-2 se esperaría que actúe en dirección opuesta a un betabloqueante (vasodilatación, efectos simpaticomiméticos), por lo que la dirección del efecto es incierta y podría ser desfavorable. El puntaje elevado de TxGNN (0.9919) es solo una predicción computacional.

La segunda predicción, **migraña con aura del tronco encefálico** (puntaje 0.9904), es un subtipo de la migraña. Su puntaje proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, por lo que no constituye evidencia independiente. Al ser un subtipo raro, es improbable que se estudie específicamente sin evidencia previa en la población general con migraña.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 5487 | BRONQ C | jbe.x 100 ml | Laboratorios Be | Vigente |
| 18230 | BRONQ C | comp.x 30 | Laboratorios Be | Vigente |
| 10116 | OXIBRON | comp.x 20 | Montpellier | Vigente |
| 3239 | OXIBRON N.F. | gts.x 30 ml | Montpellier | Vigente |
| 3238 | OXIBRON N.F. | comp.x 30 | Montpellier | Vigente |

La tabla muestra los 5 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-clenbuterol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Clenbuterol los datos contienen 5 producto(s): 5 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Montpellier | 3 |
| Laboratorio | Laboratorios Be | 2 |
| Marca comercial | BRONQ C | 2 |
| Marca comercial | OXIBRON N.F. | 2 |
| Marca comercial | OXIBRON | 1 |
| Principio activo o asociación | clenbuterol | 3 |
| Principio activo o asociación | ambroxol+clenbuterol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 5 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-clenbuterol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura de respaldo. Además, el mecanismo agonista beta-2 podría actuar en dirección contraria a la de los betabloqueantes usados en migraña, y no se dispone de datos de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias, contraindicaciones e indicación aprobada), requisito bloqueante para cualquier evaluación de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión sistemática de literatura preclínica y clínica sobre agonistas beta-2 y migraña, para aclarar la dirección del efecto
- Evaluar la compatibilidad de las vías de administración y la similitud con la indicación original una vez conocida
- Reevaluar la decisión solo si aparece evidencia independiente que respalde la dirección del efecto

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado, 5 vigentes» → productos en los datos de PAMI; cifras en el resumen rápido | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 5 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

