---
layout: default
title: Carbinoxamina
parent: Solo Predicción del Modelo (L5)
nav_order: 80
evidence_level: L5
indication_count: 5
drugbank_id: DB00748
monitor_inn: "Carbinoxamine"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
last_modified_at: 2026-11-24
description: "Carbinoxamina: nueva indicación predicha, enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 4 (en el listado vigente: 4)"
---

# Carbinoxamina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Carbinoxamina: enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Carbinoxamina es un antihistamínico H1 de primera generación con actividad anticolinérgica, comercializado en Argentina.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal (nasal cavity disease)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Carbinoxamina pertenece a la clase de los antihistamínicos H1 de primera generación y tiene además actividad anticolinérgica. Al bloquear los receptores H1, reduce la congestión nasal, la rinorrea, los estornudos y el picor mediados por histamina. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Carbinoxamina (traducción no oficial): «El maleato de carbinoxamina, un derivado de la etanolamina, es un antihistamínico con propiedades anticolinérgicas (secantes) y sedantes. La carbinoxamina parece competir con la histamina (tipo H1) por los sitios receptores de las células efectoras del tubo digestivo, los vasos sanguíneos y las vías respiratorias.» Texto original en inglés: "Carbinoxamine maleate, an ethanolamine derivative, is an antihistamine with anticholinergic (drying) and sedative properties. Carbinoxamine appears to compete with histamine (type H1) for receptor sites on effector cells in the gastrointestinal tract, blood vessels and respiratory tract." ([DailyMed: Carbzah (carbinoxamine maleate) prescribing information, IPG Pharmaceuticals, inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a845fc15-c675-4e33-840c-6a74e79d0ced), versión del 2026-10-05; consultado el 2026-11-19).

Desde ese punto de vista, un beneficio en trastornos de la cavidad nasal (por ejemplo, la rinitis alérgica) es mecanísticamente plausible. Sin embargo, el apoyo es indirecto: se sustenta en la farmacología de clase y en un puntaje de predicción alto, no en evidencia clínica recuperada.

Conviene verificar contra el prospecto si esta indicación coincide con un uso ya autorizado. De ser así, no sería un reposicionamiento propiamente dicho.

Dado que no hay ningún estudio que evalúe directamente esta enfermedad, el nivel de evidencia es L5, aunque el análisis preliminar lo había marcado como L4.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 6169 | OMEGA 100 | comp.x 50 | Omega | Vigente |
| 16869 | OMEGA 100 | jbe.x 120 ml | Omega | Vigente |
| 6168 | OMEGA 100 | comp.x 20 | Omega | Vigente |
| 6170 | OMEGA 100 | gts.x 20 ml | Omega | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-carbinoxamina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Carbinoxamina los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Omega | 4 |
| Marca comercial | OMEGA 100 | 4 |
| Principio activo o asociación | carbinoxamina | 4 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-carbinoxamina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es plausible por la farmacología de clase, pero no existen ensayos ni publicaciones que estudien directamente esta enfermedad, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones), indispensable para el cribado de seguridad
- Completar los datos del mecanismo de acción
- Verificar si la indicación coincide con un uso ya autorizado en el prospecto
- Realizar una búsqueda sistemática de ensayos clínicos y literatura sobre carbinoxamina en enfermedades de la cavidad nasal

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Carbzah (carbinoxamine maleate) prescribing information, IPG Pharmaceuticals, inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a845fc15-c675-4e33-840c-6a74e79d0ced) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

