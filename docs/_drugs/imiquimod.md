---
layout: default
title: Imiquimod
parent: Solo Predicción del Modelo (L5)
nav_order: 164
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Imiquimod: nueva indicación predicha, Neoplasia premaligna (nivel de evidencia L5). Indicación original: Verruga común, infección anogenital por virus del papiloma humano…"
monitor_inn: "IMIQUIMOD"
predicted_indications: ["pre-malignant neoplasm", "benign neoplasm of buccal mucosa", "cervical neuroblastoma", "odontogenic cyst", "benign neoplasm of tongue", "nasopharyngeal teratoma", "cystic neoplasm", "inner ear neoplasm", "neoplasm of major salivary gland", "schwannoma of jugular foramen"]
---

# Imiquimod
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

## Imiquimod: De Verrugas Comunes y Queratosis Actínica a Neoplasia Premaligna
{: .text-alpha }

## Resumen en Una Frase

Imiquimod es un modificador de la respuesta inmune de aplicación tópica, utilizado originalmente para verrugas anogenitales, queratosis actínica y carcinoma basocelular superficial.
El modelo TxGNN predice que podría ser efectivo para **neoplasia premaligna**,
con **2 ensayos clínicos** y **9 publicaciones** que actualmente respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Verruga común, infección anogenital por virus del papiloma humano, queratosis actínica y carcinoma basocelular multifocal superficial (según la base de conocimiento del modelo; las autorizaciones locales no incluyen texto de indicación) |
| Nueva Indicación Predicha | Neoplasia premaligna |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (12 de 12) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 12 (vigentes: 12) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Imiquimod es un agonista del receptor tipo Toll 7 (TLR7). Al activarlo, induce localmente la producción de interferón alfa, TNF-alfa e interleucina 12, y estimula respuestas inmunes innatas y adaptativas de tipo citotóxico. Los datos compilados para este informe no incluyen una descripción formal del mecanismo de acción, por lo que esta explicación se basa en el conocimiento general del fármaco y en el razonamiento de la evidencia revisada.

Las indicaciones originales (queratosis actínica, verrugas por HPV, carcinoma basocelular superficial) comparten con las lesiones premalignas el hecho de ser alteraciones epiteliales localizadas, muchas de ellas asociadas a HPV, en las que la activación inmune local puede eliminar células anormales. La queratosis actínica es en sí misma una lesión premaligna, por lo que la nueva indicación se solapa con un uso ya establecido.

La evidencia es de apoyo pero heterogénea según la localización anatómica: incluye queratosis actínica, neoplasia intraepitelial vulvar, anal y cervical, y papulosis bowenoide.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00175643](https://clinicaltrials.gov/study/NCT00175643) | Fase 3 | Completado | 20 | Estudio abierto de imiquimod 5% crema, 3 días por semana en 1 o 2 ciclos, para queratosis actínica en la cabeza; evalúa la duración del efecto. Pequeño y de un solo brazo. |
| [NCT02329171](https://clinicaltrials.gov/study/NCT02329171) | Fase 3 | Terminado | 9 | Ensayo aleatorizado de imiquimod tópico en neoplasia intraepitelial cervical de alto grado, como alternativa a la escisión. Terminado con solo 9 participantes, sin potencia para concluir sobre eficacia. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [23235673](https://pubmed.ncbi.nlm.nih.gov/23235673/) | 2012 | Revisión (Cochrane) | Cochrane Database Syst Rev | Intervenciones para neoplasia intraepitelial del canal anal, condición premaligna asociada a HPV |
| [21491403](https://pubmed.ncbi.nlm.nih.gov/21491403/) | 2011 | Revisión (Cochrane) | Cochrane Database Syst Rev | Intervenciones médicas para neoplasia intraepitelial vulvar de alto grado |
| [26516853](https://pubmed.ncbi.nlm.nih.gov/26516853/) | 2015 | Revisión | Int J Mol Sci | Tratamientos combinados con terapia fotodinámica para cáncer de piel no melanoma |
| [15584683](https://pubmed.ncbi.nlm.nih.gov/15584683/) | 2004 | Revisión | Semin Cutan Med Surg | Estrategias tópicas (fluorouracilo, diclofenaco, imiquimod, terapia fotodinámica) para cáncer de piel no melanoma y lesiones precursoras |
| [20505896](https://pubmed.ncbi.nlm.nih.gov/20505896/) | 2010 | Revisión | Skin Therapy Lett | Manejo actual de la queratosis actínica, lesión premaligna que puede progresar a carcinoma escamoso |
| [30284955](https://pubmed.ncbi.nlm.nih.gov/30284955/) | 2019 | Reporte de caso | Int J STD AIDS | Tratamiento exitoso de neoplasia intraepitelial vulvar de alto grado con imiquimod 5% en receptora de trasplante renal |
| [15601490](https://pubmed.ncbi.nlm.nih.gov/15601490/) | 2004 | Reporte de caso | Int J STD AIDS | Papulosis bowenoide del pene resuelta con imiquimod 5% tópico, bien tolerada |
| [29500135](https://pubmed.ncbi.nlm.nih.gov/29500135/) | 2018 | Preclínico | Urol Oncol | Farmacocinética de agonistas TLR7 (TMX-101, TMX-202) en modelo de rata; los agonistas TLR7 se usan en lesiones cutáneas (pre)malignas |
| [18931984](https://pubmed.ncbi.nlm.nih.gov/18931984/) | 2008 | Otro | Hautarzt | Caso de poroqueratosis actínica superficial diseminada con lesiones resistentes a tratamiento tópico |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 43203 | VIROSUPRIL | 5% cr.x 5 g | Megalabs Argent | Vigente |
| 43878 | IMIMORE | 5% cr.sob.x 24 x 0.25 g | Panalab | Vigente |
| 52441 | IMIMORE | 5% cr.x 3 g | Panalab | Vigente |
| 52442 | IMIMORE | 5% cr.x 6 g | Panalab | Vigente |
| 33157 | MIQUIMOD | 5% cr.x 3 g | Lazar | Vigente |

La tabla muestra 5 de los 12 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de monofármaco; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. También existen presentaciones al 3,75% (VIROSUPRIL 3.75 y MIQUIMOD) y otras presentaciones en sobres (IMIMORE) y de uso dermatológico (MODULCASS).

<!-- review:begin ar-lic-20261125-imiquimod-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Se registran 10 autorizaciones vigentes, todas de monofármaco y ninguna cancelada.» Corregido: desde el 2026-11-25 se incorporan a los datos los productos del listado vigente de PAMI posteriores a marzo de 2026, con el mismo criterio de recogida; la frase ya no coincidía con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Actualizado el 2026-12-01: se quitaron las cifras y los estados fijos de los productos; la situación actual está en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125-imiquimod-1 -->

<!-- review:begin ar-lf-20261225-imiquimod-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Imiquimod los datos contienen 12 producto(s): 12 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Panalab | 5 |
| Laboratorio | Lazar | 3 |
| Laboratorio | Megalabs Argent | 2 |
| Laboratorio | Cassará | 2 |
| Marca comercial | IMIMORE | 5 |
| Marca comercial | MIQUIMOD | 3 |
| Marca comercial | MODULCASS | 2 |
| Marca comercial | VIROSUPRIL | 1 |
| Marca comercial | VIROSUPRIL 3.75 | 1 |
| Principio activo o asociación | imiquimod | 12 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 12 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-imiquimod-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no provienen del prospecto): respuesta fotoparoxística, enfermedad por fotosensibilidad, enfermedad autoinmune, enfermedad de injerto contra huésped y quemadura solar.
- **Interacciones farmacológicas**: se identificaron 59 interacciones potenciales, todas con nivel de gravedad sin clasificar. Entre las listadas figuran pantoprazol, morfina, omeprazol, lansoprazol, prednisona, simvastatina, warfarina, clopidogrel, hidroxicloroquina y ácido acetilsalicílico.
- **Señales de la literatura**: se describieron un caso de eritema multiforme con imiquimod tópico y un caso de liquen planopilar tras su uso. En mucosa oral, una publicación reportó conversión maligna de una papilomatosis oral florida durante el tratamiento, por lo que el uso fuera de indicación en esa zona requiere cautela.

Para advertencias y contraindicaciones oficiales, consultar el prospecto aprobado por ANMAT.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
El mecanismo inmunomodulador es plausible y coincide con el uso aprobado en queratosis actínica, y existen un ensayo de Fase 3 completado y varias revisiones de apoyo. Sin embargo, los ensayos son pequeños (n=20 y n=9, este último terminado prematuramente) y la evidencia es heterogénea según el sitio anatómico, por lo que se recomienda avanzar con salvaguardas.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones), actualmente sin datos y que impide completar el filtro de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir qué tipo de lesión premaligna se prioriza (queratosis actínica, neoplasia intraepitelial vulvar, anal o cervical), ya que la evidencia varía entre ellas.
- Ensayos controlados con mayor tamaño muestral, dado que el único ensayo aleatorizado se terminó con 9 participantes.
- Plan de monitoreo de seguridad, con atención a reacciones cutáneas locales, fotosensibilidad y pacientes con enfermedades autoinmunes o inmunosuprimidos.

**Otras predicciones del modelo (para referencia):** neoplasia benigna de mucosa bucal y quiste odontogénico (nivel L4, pregunta de investigación; la primera con una señal de seguridad por resolver), y neoplasia benigna de lengua, neoplasia quística, neoplasia del oído interno y otras (L4-L5, en espera por falta de evidencia).

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Número de autorizaciones eliminado | Corregido (revisado el 2026-12-01; versión anterior conservada en el registro) | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 12 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

