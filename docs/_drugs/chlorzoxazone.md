---
layout: default
title: Chlorzoxazone
parent: Solo Predicción del Modelo (L5)
nav_order: 96
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Chlorzoxazone: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). Indicación original: No disponible en las autorizaciones de ANMAT (los textos de indicació…"
monitor_inn: "chlorzoxazone"
predicted_indications: ["migraine disorder", "nephrogenic syndrome of inappropriate antidiuresis", "migraine with brainstem aura", "pulmonary hypertension", "atrophoderma vermiculata", "ulerythema ophryogenesis", "kyphoscoliotic heart disease", "rheumatoid arthritis"]
---

# Chlorzoxazone
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Clorzoxazona: De Relajante Muscular a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Clorzoxazona es un relajante muscular de acción central, comercializado en Argentina principalmente en productos asociados a ibuprofeno (línea Ibupirac Flex). El modelo TxGNN predice que podría ser efectiva para **trastorno de migraña**, aunque hasta ahora no existen ensayos clínicos registrados y solo se dispone de **3 publicaciones** indirectas (dos revisiones y un estudio en ratones) que no abordan la migraña con clorzoxazona de forma directa.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las autorizaciones de ANMAT (los textos de indicación están vacíos); uso conocido como relajante muscular en dolor y espasmo musculoesquelético |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0,9973 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (7 de 7) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 7 (vigentes: 7) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado del fármaco. Según la información conocida, la clorzoxazona es un relajante muscular de acción central que además se describe como activador de canales de potasio dependientes de calcio (tipo SK/BK). Su uso en dolor musculoesquelético está establecido, pero no hay datos que respalden su uso en migraña.

La conexión propuesta es indirecta. Mutaciones en el gen CACNA1A (canal CaV2.1) se asocian con ataxia cerebelosa, migraña hemipléjica familiar y epilepsia. En un modelo murino con ganancia de función de CaV2.1, los activadores de canales de K⁺ dependientes de Ca²⁺ aliviaron la ataxia. En teoría, un efecto similar podría atenuar la hiperexcitabilidad neuronal en ciertas formas de migraña con componente de canalopatía.

Es importante subrayar que esta lógica es especulativa: la literatura recuperada trata de ataxia cerebelosa y vértigo, no de migraña tratada con clorzoxazona. El puntaje alto de TxGNN (0,9973) es únicamente una predicción computacional.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27083881](https://pubmed.ncbi.nlm.nih.gov/27083881/) | 2016 | Revisión | Journal of Neurology | Panorama de la farmacoterapia de trastornos cerebelosos y vestibulares centrales; la 4-aminopiridina se recomienda para el nistagmo. No trata la clorzoxazona en migraña |
| [24000301](https://pubmed.ncbi.nlm.nih.gov/24000301/) | 2013 | Revisión | Deutsches Ärzteblatt International | Tratamiento y evolución natural del vértigo periférico y central; la migraña vestibular representa cerca del 11 % de los casos |
| [23115190](https://pubmed.ncbi.nlm.nih.gov/23115190/) | 2012 | Preclínico (modelo animal) | The Journal of Neuroscience | En ratones con mutación Cacna1a, los activadores de canales de K⁺ dependientes de Ca²⁺ aliviaron la ataxia cerebelosa causada por corrientes CaV2.1 aumentadas |

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 51613 | IBUPIRAC FLEX CAPSULAS BLANDAS | 400 mg cáps.bl.x 20 | Pfizer | Vigente |
| 15696 | IBUPIRAC FLEX | 400 mg comp.rec.x 20 | Pfizer | Vigente |
| 51612 | IBUPIRAC FLEX CAPSULAS BLANDAS | 400 mg cáps.bl.x 10 | Pfizer | Vigente |
| 36771 | IBUPIRAC FLEX 600 | comp.rec.x 10 | Pfizer | Vigente |
| 49033 | IBUPIRAC FLEX 600 | comp.rec.x 20 | Pfizer | Vigente |

La tabla muestra 5 de los 7 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de Pfizer (IBUPIRAC FLEX) y de Siegfried (FLEXINA 600); las cifras actualizadas y el estado de cada autorización están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-chlorzoxazone-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Hay 7 autorizaciones vigentes en total (6 de Pfizer y 1 de Siegfried, Flexina 600); se muestran las 5 principales.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-chlorzoxazone-1 -->

---

<!-- review:begin ar-lf-20261225-chlorzoxazone-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Chlorzoxazone los datos contienen 7 producto(s): 7 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Pfizer | 6 |
| Laboratorio | Siegfried | 1 |
| Marca comercial | IBUPIRAC FLEX CAPSULAS BLANDAS | 2 |
| Marca comercial | IBUPIRAC FLEX | 2 |
| Marca comercial | IBUPIRAC FLEX 600 | 2 |
| Marca comercial | FLEXINA 600 | 1 |
| Principio activo o asociación | ibuprofeno+clorzoxazona | 7 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 7 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-chlorzoxazone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, abuso/dependencia de sustancias, lesión hepática inducida por fármacos e intoxicación por paracetamol.
- **Interacciones farmacológicas**: se identificaron 72 interacciones potenciales. Entre las principales:
  - **Mayores**: morfina y morfina liposomal.
  - **Moderadas**: dronabinol, metoclopramida, nabilona, naltrexona, opio, sibutramina, etanol y prometazina.
  - Otras con nivel no clasificado: doxiciclina, metformina, omeprazol, lansoprazol, prednisona, simvastatina, ranitidina, bupropión, ácido fólico y warfarina.

Para el resto de la información de seguridad (advertencias y contraindicaciones oficiales), consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para migraña se apoya solo en el puntaje computacional de TxGNN y en una relación mecanística indirecta, sin ensayos clínicos ni literatura que evalúe la clorzoxazona en migraña (nivel L5). Además, el perfil hepático de la clorzoxazona y las interacciones con depresores del sistema nervioso central requieren cautela.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones oficiales), indispensable para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank) y verificar la activación de canales de K⁺ relevante para migraña.
- Realizar estudios preclínicos en modelos de migraña y una revisión sistemática dirigida.
- Evaluar la seguridad hepática en la población con migraña antes de considerar ensayos clínicos.
- Otras predicciones del modelo (p. ej., artritis reumatoide, nivel L4) solo respaldarían un uso sintomático complementario del dolor; el resto carece de evidencia (L5).

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «7 vigentes (6 Pfizer, 1 Siegfried)» → titulares Pfizer y Siegfried; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 7 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

