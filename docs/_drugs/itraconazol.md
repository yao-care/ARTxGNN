---
layout: default
title: Itraconazol
parent: Solo Predicción del Modelo (L5)
nav_order: 218
evidence_level: L5
indication_count: 1
drugbank_id: DB01167
monitor_inn: "Itraconazole"
predicted_indications: ["pneumocystosis"]
last_modified_at: 2026-11-24
description: "Itraconazol: nueva indicación predicha, Neumocistosis (pneumocystosis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 20 (en el listado vigente: 20)"
---

# Itraconazol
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

## Itraconazol: Neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Itraconazol es un antifúngico triazólico comercializado en Argentina en varias presentaciones.
El modelo TxGNN predice que podría ser efectivo para **Neumocistosis (pneumocystosis)**,
pero no hay **ningún ensayo clínico** y las **20 publicaciones** recuperadas solo mencionan al itraconazol de forma indirecta, por lo que la evidencia directa es nula.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (20 de 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 20 (vigentes: 20) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Itraconazol es un antifúngico triazólico que inhibe la enzima lanosterol 14-alfa-desmetilasa (CYP51) de los hongos, bloqueando la síntesis de ergosterol de la membrana celular.

Sin embargo, *Pneumocystis jirovecii* carece de ergosterol en su membrana y utiliza colesterol y otros esteroles, por lo que el mecanismo clásico de los azoles no se espera que sea eficaz. El puntaje alto (0,9934) probablemente refleja la cercanía en la red de relaciones con otras infecciones fúngicas y oportunistas, y no un mecanismo validado.

La literatura recuperada menciona al itraconazol sobre todo en la profilaxis o el tratamiento de otras infecciones fúngicas (histoplasmosis, infección por *Emmonsia*, infecciones fúngicas invasivas en pacientes trasplantados y neutropénicos), en poblaciones que también tienen riesgo de neumocistosis. Esto es coincidencia indirecta, no evidencia de actividad contra *Pneumocystis*. El tratamiento y la profilaxis de primera línea es trimetoprima-sulfametoxazol, con alternativas como pentamidina, atovacuona y dapsona.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna de las publicaciones estudia directamente el itraconazol en neumocistosis. Se destacan las más relevantes (el tipo indicado es el clasificado en los datos compilados):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Revisión | Clin Infect Dis | Profilaxis antimicrobiana en neutropenia febril; trimetoprima-sulfametoxazol es muy eficaz para prevenir la neumonía por *Pneumocystis* |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisión | Drugs | Terapia y profilaxis de infecciones sistémicas por protozoos, incluido *Pneumocystis carinii* |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Revisión | Semin Respir Infect | Infecciones tras trasplante pulmonar y estrategias de prevención |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Revisión | BMJ Clin Evid | Profilaxis primaria y secundaria de infecciones oportunistas en VIH |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Cohorte | Transplant Proc | Infecciones fúngicas invasivas tras trasplante renal en un centro |
| [7859871](https://pubmed.ncbi.nlm.nih.gov/7859871/) | 1995 | Cohorte | Eur J Haematol | Tratamiento de soporte ambulatorio en leucemia mieloide aguda con ciprofloxacino, cotrimoxazol e itraconazol |
| [29374650](https://pubmed.ncbi.nlm.nih.gov/29374650/) | 2018 | Reporte de caso | BMJ Case Rep | Coinfección de *P. jirovecii* e histoplasmosis pulmonar en un paciente con VIH |
| [14760976](https://pubmed.ncbi.nlm.nih.gov/14760976/) | 2003 | Reporte de caso | Int J Med Microbiol | Infección granulomatosa pulmonar por *Emmonsia* inicialmente interpretada como neumonía por *Pneumocystis* |
| [8187612](https://pubmed.ncbi.nlm.nih.gov/8187612/) | 1994 | Reporte de caso | Dtsch Med Wochenschr | Histoplasmosis diseminada en SIDA, inicialmente tratada como neumonía por *Pneumocystis* |

## Información de Mercado en Argentina

Los productos de itraconazol de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. Principales presentaciones:

<!-- review:begin ar-lic-20261201s-itraconazol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «El itraconazol está comercializado en Argentina con 20 autorizaciones vigentes, todas de productos de un solo principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-itraconazol-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 35342 | MICOTENK | 100 mg comp.rec.x 30 | Biotenk | Vigente |
| 32877 | PANASTAT | cáps.x 15 | Panalab | Vigente |
| 28998 | SPORANOX | caps.x 10 | Janssen-Cilag | Vigente |
| 38963 | PANASTAT 200 | cáps.x 7 | Panalab | Vigente |
| 52804 | SALIMIDIN 200 | 200 mg cáps.x 21 | Megalabs Argent | Vigente |

La tabla muestra 5 de los 20 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-itraconazol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Itraconazol los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Panalab | 6 |
| Laboratorio | Janssen-Cilag | 5 |
| Laboratorio | Megalabs Argent | 5 |
| Laboratorio | Biotenk | 2 |
| Laboratorio | Cassará | 2 |
| Marca comercial | SPORANOX | 4 |
| Marca comercial | PANASTAT 200 | 4 |
| Marca comercial | SALIMIDIN 200 | 3 |
| Marca comercial | MICOTENK | 2 |
| Marca comercial | PANASTAT | 2 |
| Marca comercial | SALIMIDIN 100 | 2 |
| Marca comercial | otros 3 valor(es) | 3 |
| Principio activo o asociación | itraconazol | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-itraconazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen directamente el itraconazol en neumocistosis, y el mecanismo conocido (inhibición de ergosterol) no es plausible porque *Pneumocystis* carece de ergosterol. El puntaje alto del modelo no está respaldado por evidencia real, y existen tratamientos de primera línea bien establecidos.

**Para avanzar se necesita:**
- Estudios preclínicos que demuestren actividad del itraconazol contra *Pneumocystis jirovecii*
- Datos del mecanismo de acción que justifiquen una vía alternativa a la inhibición de CYP51
- Información de seguridad del prospecto de ANMAT (advertencias, contraindicaciones e interacciones)
- Comparación con trimetoprima-sulfametoxazol, pentamidina, atovacuona y dapsona antes de considerar cualquier ensayo clínico

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado, 20 vigentes» → monofármaco; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

