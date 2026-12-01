---
layout: default
title: Azitromicina
parent: Solo Predicción del Modelo (L5)
nav_order: 41
evidence_level: L5
indication_count: 10
drugbank_id: DB00207
monitor_inn: "Azithromycin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
last_modified_at: 2026-11-24
description: "Azitromicina: nueva indicación predicha, síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Azitromicina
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

## Azitromicina: síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Resumen en Una Frase

Azitromicina es un antibiótico macrólido con propiedades inmunomoduladoras, comercializado en Argentina con numerosas autorizaciones vigentes.
El modelo TxGNN predice que podría ser efectivo para **síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)**, pero **no se encontraron ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) |
| Puntaje de Predicción TxGNN | 0.9981 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Azitromicina (traducción no oficial): «La azitromicina es un fármaco antibacteriano macrólido. […] La azitromicina actúa uniéndose al ARNr 23S de la subunidad ribosómica 50S de los microorganismos sensibles, lo que inhibe la síntesis de proteínas bacterianas e impide el ensamblaje de la subunidad ribosómica 50S.» Texto original en inglés: "Azithromycin is a macrolide antibacterial drug. […] Azithromycin acts by binding to the 23S rRNA of the 50S ribosomal subunit of susceptible microorganisms inhibiting bacterial protein synthesis and impeding the assembly of the 50S ribosomal subunit." ([DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a), versión del 2026-09-09; consultado el 2026-11-19). Según la información general conocida, es un antibiótico macrólido con propiedades inmunomoduladoras.

No se identificó una relación biológica clara entre la azitromicina y la hiperviscosidad sérica. El puntaje alto del modelo TxGNN refleja una predicción basada en redes de relaciones, sin respaldo clínico ni bibliográfico.

Por lo tanto, la plausibilidad mecanística es muy débil y esta predicción debe considerarse solo una hipótesis exploratoria.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Los productos recogidos en estos datos son de un solo principio activo; los datos solo incluyen una parte de los productos (las cifras actualizadas y el estado de cada autorización están en el resumen rápido y en la tabla de esta sección). A continuación se muestran las 5 principales:

<!-- review:begin ar-lic-20261201s-azitromicina-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Se registran al menos 20 autorizaciones, todas vigentes y de producto de un solo principio activo; la lista puede ser parcial.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-azitromicina-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 41365 | AZIBIOTIC 500 | comp.rec.ran.x 5 | Baliarda | Vigente |
| 36595 | AZITROX | 500 mg comp.x 3 | Austral | Vigente |
| 43892 | AZITRONA KLONAL | 500 mg comp.x 6 | Klonal | Vigente |
| 17244 | MACROMAX | 500 mg comp.x 3 | Siegfried | Vigente |
| 18733 | MISULTINA | 500 mg comp.rec.x 6 | Laboratorios Be | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que estudien directamente esta enfermedad, y no existe un fundamento biológico identificable que vincule la azitromicina con la hiperviscosidad sérica. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis mecanística plausible
- Revisión sistemática de la literatura y estudios preclínicos que respalden la relación
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a) |
| 2026-12-01 | «al menos 20, todas vigentes» → monofármaco; recogida parcial; cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

