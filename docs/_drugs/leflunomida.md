---
layout: default
title: Leflunomida
parent: Solo Predicción del Modelo (L5)
nav_order: 227
evidence_level: L5
indication_count: 2
drugbank_id: DB01097
monitor_inn: "Leflunomide"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-11-24
description: "Leflunomida: nueva indicación predicha, síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 8 (en el listado vigente: 8)"
---

# Leflunomida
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

## Leflunomida: síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## Resumen en Una Frase

Leflunomida es un inmunomodulador antiproliferativo que actúa, a través de su metabolito activo teriflunomida, inhibiendo la enzima dihidroorotato deshidrogenasa (DHODH).
El modelo TxGNN predice que podría ser efectivo para **síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (8 de 8) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

En realidad, la evidencia disponible **no respalda** un vínculo terapéutico creíble. Leflunomida, mediante teriflunomida, inhibe la DHODH, reduce la síntesis de pirimidinas y frena la proliferación de linfocitos. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que este resumen se basa en el conocimiento farmacológico general.

Los síndromes de braquidactilia-sindactilia son malformaciones congénitas de las extremidades causadas por defectos de genes del desarrollo. Un inmunomodulador antiproliferativo no puede corregir una malformación estructural presente desde la embriogénesis.

Además, la inhibición de DHODH se asocia con teratogenicidad (defectos de extremidades y craneofaciales) y leflunomida está contraindicada en el embarazo. El puntaje alto (0,9993) probablemente es un artefacto de proximidad en la red del modelo y no una señal terapéutica real; el mecanismo apunta más bien a un posible daño.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Los productos de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-leflunomida-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Hay 8 autorizaciones vigentes, todas de producto de un solo principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-leflunomida-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 51313 | FLUXAP | 20 mg comp.rec.x 30 | Trb-Pharma | Vigente |
| 33168 | AFIANCEN | 20 mg comp.rec.x 30 | Eurofarma | Vigente |
| 54995 | FLUDART | 20 mg comp.rec.x 30 | Craveri | Vigente |
| 23537 | ARAVA | 20 mg comp.x 30 | Sanofi-Aventis | Vigente |
| 26578 | FILARTROS | 20 mg comp.rec.x 30 | Teva Argentina | Vigente |

La tabla muestra 5 de los 8 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Como referencia mecanística, la inhibición de DHODH se asocia con teratogenicidad y leflunomida está contraindicada en el embarazo.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin estudios que evalúen esta enfermedad, y el mecanismo de acción no ofrece un camino plausible de beneficio; además, el perfil teratogénico representa un riesgo en trastornos del desarrollo.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente esta enfermedad
- Datos detallados del mecanismo de acción
- Información de advertencias y contraindicaciones del prospecto de ANMAT
- Evaluación de seguridad específica del riesgo teratogénico

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «8 vigentes» → monofármaco; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

