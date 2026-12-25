---
layout: default
title: Thiocolchicoside
parent: Solo Predicción del Modelo (L5)
nav_order: 234
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Thiocolchicoside: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: No disponible en las autorizaciones registradas (el texto de indicaci…"
monitor_inn: "thiocolchicoside"
drugbank_id: DB11582
predicted_indications: ["insomnia (disease)", "alcohol withdrawal delirium"]
---

# Thiocolchicoside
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

## Tiocolchicósido: De Indicación No Especificada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Tiocolchicósido es un derivado semisintético de la colchicósida, utilizado como relajante muscular y comercializado en Argentina bajo la marca MOLAGAR; los datos compilados no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **insomnio** (y, en segundo lugar, para delirium por abstinencia alcohólica), pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección. Se trata únicamente de una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las autorizaciones registradas (el texto de indicación está vacío); como referencia, se lo conoce como relajante muscular |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados no incluyen el mecanismo de acción original del fármaco. Según la información farmacológica conocida, el tiocolchicósido es un derivado semisintético de la colchicósida usado como relajante muscular. Su farmacología mejor caracterizada es el antagonismo competitivo de los receptores GABA-A y, en menor medida, de los receptores de glicina sensibles a estricnina. La modulación de GABA-A es una vía plausible para la sedación, lo que ofrece un vínculo teórico con el insomnio.

Sin embargo, existe un conflicto de dirección importante: el tiocolchicósido actúa como **antagonista** de GABA-A y tiene potencial proconvulsivante, lo cual es opuesto a la modulación GABAérgica positiva de los hipnóticos establecidos (benzodiazepinas, fármacos Z). El puntaje alto de TxGNN (0.9989) proviene de una predicción basada en redes, sin ensayos clínicos ni literatura que la sustenten, por lo que el vínculo mecanístico no puede verificarse con la evidencia disponible.

La segunda predicción, **delirium por abstinencia alcohólica** (puntaje 0.9921), presenta el mismo problema: este cuadro implica hipofunción GABAérgica e hiperexcitabilidad glutamatérgica, y un antagonista de GABA-A podría empeorar, no aliviar, la hiperexcitabilidad neuronal y el riesgo de convulsiones. El tratamiento de primera línea (benzodiazepinas) potencia la señal GABA-A, por lo que el mecanismo propuesto parece direccionalmente inconsistente.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 45510 | MOLAGAR | 4 mg a.x 6 | Finadiet | Vigente |
| 45397 | MOLAGAR | 4 mg comp.x 20 | Finadiet | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

---

<!-- review:begin ar-lf-20261225-thiocolchicoside-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Thiocolchicoside los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Finadiet | 2 |
| Marca comercial | MOLAGAR | 2 |
| Principio activo o asociación | tiocolchicosido | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-thiocolchicoside-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como señal de alerta mecanística (no proveniente del texto del prospecto), se describe que el tiocolchicósido se asocia con convulsiones en estudios en animales y en farmacovigilancia clínica, lo que es especialmente relevante para las indicaciones predichas. No se encontraron interacciones farmacológicas registradas en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ambas predicciones (insomnio y delirium por abstinencia alcohólica) son solo del modelo (nivel L5), sin ensayos ni literatura, y su mecanismo contradice la farmacología conocida del fármaco (antagonismo de GABA-A con riesgo proconvulsivante).

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones), que es un vacío bloqueante para el análisis de seguridad
- Confirmar el mecanismo de acción en DrugBank y resolver la inconsistencia direccional con GABA-A
- Realizar una revisión sistemática de literatura y estudios preclínicos que respalden (o refuten) un efecto sobre el sueño
- Evaluar con especial cuidado el riesgo de convulsiones antes de considerar cualquier estudio clínico
- Completar el texto de las indicaciones aprobadas de las dos autorizaciones locales

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

