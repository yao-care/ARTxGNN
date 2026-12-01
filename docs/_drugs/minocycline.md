---
layout: default
title: Minocycline
parent: Solo Predicción del Modelo (L5)
nav_order: 191
evidence_level: L5
indication_count: 2
monitor_inn: "minocycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis"]
last_modified_at: 2026-11-24
description: "Minocycline: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 8 (en el listado vigente: 8)"
---

# Minocycline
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

## Minociclina: antibiótico de la clase de las tetraciclinas → queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Minociclina es un antibiótico de la familia de las tetraciclinas que se comercializa actualmente en Argentina.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero hasta ahora **no hay ensayos clínicos ni publicaciones** en los datos compilados para este informe que respalden esta dirección; el único sustento es el puntaje del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0,9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (8 de 8) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción de la minociclina, por lo que no es posible un análisis mecanístico detallado. Como antibiótico de la clase de las tetraciclinas, su acción antibacteriana es conocida.

Más allá de su efecto antibacteriano, se le atribuyen propiedades antiinflamatorias: inhibición de metaloproteinasas de matriz (por ejemplo, MMP-9), supresión de la actividad de citocinas y efectos antiapoptóticos. Estas propiedades podrían ser relevantes para la inflamación de la superficie ocular. Otros fármacos de la misma clase, como la doxiciclina, se utilizan en afecciones inflamatorias de la superficie ocular, lo que aporta una plausibilidad indirecta a nivel de clase.

Cabe subrayar que este razonamiento es una inferencia farmacológica general y no está respaldado por estudios incluidos en los datos compilados. La compatibilidad de vía de administración tampoco ha sido evaluada: las presentaciones locales son comprimidos de uso oral.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 55081 | LIMAFIL 50 | 50 mg comp.x 30 | Casasco | Vigente |
| 32863 | SEBOCLEAR 100 | comp.rec.x 30 | Megalabs Argent | Vigente |
| 25427 | MEIBI | 50 mg comp.x 30 | Megalabs Argent | Vigente |
| 47719 | MINOCICLINA RICHET | 100 mg comp.x 30 | Richet | Vigente |
| 32862 | SEBOCLEAR 100 | comp.rec.x 10 | Megalabs Argent | Vigente |

La tabla muestra 5 de los 8 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-minocycline-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Se muestran 5 de las 8 autorizaciones vigentes, todas de producto de un solo principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-minocycline-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se registran 272 interacciones en total. Entre las principales:
  - Gravedad mayor: isotretinoína y acitretina.
  - Gravedad moderada: etinilestradiol, amoxicilina, ampicilina, ácido aminolevulínico tópico, asparaginasa, balsalazida, subcitrato de bismuto y potasio, fosfato y acetato de calcio, brentuximab vedotina, cannabidiol, citrato de sodio.
  - Gravedad menor: acetazolamida, hidroclorotiazida, amilorida, bumetanida.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo (0,9963), sin ensayos clínicos ni literatura que estudien esta enfermedad (nivel L5). El mecanismo de acción no está disponible y la plausibilidad antiinflamatoria es una inferencia no verificada.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre tetraciclinas (minociclina y doxiciclina) en enfermedades inflamatorias de la superficie ocular.
- Datos del mecanismo de acción de la minociclina.
- Evaluación de la compatibilidad de vía y formulación (oral frente a ocular).
- Obtención y revisión del prospecto de ANMAT (advertencias y contraindicaciones), actualmente no disponible.
- Estudios preclínicos o ensayos piloto específicos en queratoconjuntivitis epitelial punteada antes de reconsiderar la decisión.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «5 de las 8 vigentes» → monofármaco; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

