---
layout: default
title: Verapamil
parent: Solo Predicción del Modelo (L5)
nav_order: 243
evidence_level: L5
indication_count: 6
monitor_inn: "verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
last_modified_at: 2026-11-24
description: "Verapamil: nueva indicación predicha, Bloqueo de rama obsoleto (obsolete bundle branch block) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 4 (en el listado vigente: 4)"
---

# Verapamil
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Verapamilo: bloqueador de canales de calcio tipo L → bloqueo de rama obsoleto (obsolete bundle branch block)
{: .text-alpha }

## Resumen en Una Frase

Verapamilo es un bloqueador de los canales de calcio tipo L que se comercializa actualmente en Argentina.
El modelo TxGNN predice que podría ser efectivo para **bloqueo de rama obsoleto (obsolete bundle branch block)**, pero no hay ensayos clínicos ni publicaciones que respalden esta dirección, por lo que se trata solo de una predicción del modelo. Además, el término de la enfermedad está marcado como obsoleto, lo que sugiere un artefacto de la ontología.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Bloqueo de rama obsoleto (obsolete bundle branch block) |
| Puntaje de Predicción TxGNN | 0,9962 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Verapamil (traducción no oficial): «Angina: El mecanismo de acción preciso del clorhidrato de verapamilo como agente antianginoso aún no se ha determinado por completo, pero incluye los dos mecanismos siguientes: 1. Relajación y prevención del espasmo de las arterias coronarias: El clorhidrato de verapamilo dilata las arterias coronarias principales y las arteriolas coronarias, tanto en las regiones normales como en las isquémicas, y es un potente inhibidor del espasmo de las arterias coronarias, ya sea espontáneo o inducido por ergonovina.» Texto original en inglés: "Angina: The precise mechanism of action of verapamil hydrochloride as an antianginal agent remains to be fully determined, but includes the following two mechanisms: 1. Relaxation and prevention of coronary artery spasm: Verapamil hydrochloride dilates the main coronary arteries and coronary arterioles, both in normal and ischemic regions, and is a potent inhibitor of coronary artery spasm, whether spontaneous or ergonovine-induced." ([DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c), versión del 2026-10-30; consultado el 2026-11-19). Según la información conocida, el verapamilo bloquea los canales de calcio tipo L y enlentece la conducción en el nodo auriculoventricular.

El bloqueo de rama compromete la conducción infranodal (sistema His-Purkinje), donde el bloqueo de canales de calcio no se espera que ayude y podría empeorar los trastornos de conducción. El puntaje alto parece reflejar la cercanía en el modelo con indicaciones de arritmias, y no un efecto terapéutico plausible.

En conjunto, la predicción carece de respaldo mecanístico y clínico. Debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 23137 | VERAL | rtd.240 mg comp.x 30 | Siegfried | Vigente |
| 20438 | ISOPTINO | 80 mg comp.rec.x 30 | Abbott EPD | Vigente |
| 2141 | ISOPTINO MD | 240 mg comp. rec.x 30 | Abbott EPD | Vigente |
| 4642 | ISOPTINO RETARD | 120 mg comp.rec.x 20 | Abbott EPD | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-verapamil-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las cuatro autorizaciones figuran como vigentes y corresponden a productos de un solo principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-verapamil-1 -->

<!-- review:begin ar-lf-20261225-verapamil-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Verapamil los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Abbott EPD | 3 |
| Laboratorio | Siegfried | 1 |
| Marca comercial | VERAL | 1 |
| Marca comercial | ISOPTINO | 1 |
| Marca comercial | ISOPTINO MD | 1 |
| Marca comercial | ISOPTINO RETARD | 1 |
| Principio activo o asociación | verapamilo | 4 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-verapamil-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se registraron 328 interacciones. Entre las principales figuran la loperamida (nivel mayor) y, con nivel moderado, hidrocortisona, metformina, bupropión, aprepitant, ácido acetilsalicílico, dexametasona, cimetidina y claritromicina.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún estudio que evalúe verapamilo en esta enfermedad, el término está marcado como obsoleto y el mecanismo de acción del fármaco no sugiere beneficio en el bloqueo infranodal; incluso podría empeorar la conducción.

**Para avanzar se necesita:**
- Confirmar si el término de la enfermedad corresponde a un artefacto de la ontología o a una entidad clínica vigente
- Datos del mecanismo de acción y del prospecto aprobado en Argentina (advertencias y contraindicaciones)
- Evidencia preclínica o clínica que estudie directamente esta enfermedad antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c) |
| 2026-12-01 | «las cuatro vigentes» → monofármaco; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

