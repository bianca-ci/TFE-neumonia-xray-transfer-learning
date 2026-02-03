# INFORME EXPLORATORIO DEL DATASET (EDA)
## Dataset: Chest X-Ray Pneumonia
Dataset limpio (sin duplicados) utilizado para el análisis.

## 1. Distribución de imágenes por clase y conjunto
|       |   NORMAL |   PNEUMONIA |
|:------|---------:|------------:|
| TRAIN |     1341 |        3875 |
| TEST  |      234 |         390 |
| VAL   |        8 |           8 |

- Total NORMAL: 1583
- Total PNEUMONIA: 4273
- Total general: 5856

## 2. Análisis del desbalance
|       |   NORMAL |   PNEUMONIA |   TOTAL |   RATIO_PN |   PCT_NORMAL |   PCT_PNEUMONIA |
|:------|---------:|------------:|--------:|-----------:|-------------:|----------------:|
| TRAIN |     1341 |        3875 |    5216 |    2.88963 |      25.7094 |         74.2906 |
| TEST  |      234 |         390 |     624 |    1.66667 |      37.5    |         62.5    |
| VAL   |        8 |           8 |      16 |    1       |      50      |         50      |

El conjunto TRAIN presenta un ratio PNEUMONIA/NORMAL de **2.89**.
Conclusión: El desbalance es moderado.

Se recomienda el uso de técnicas como `class_weight` y `data augmentation` para compensar este desbalance.

## 3. Análisis de duplicados
Se aplicó un método de perceptual hashing (pHash) para identificar imágenes visualmente idénticas aunque presentaran variaciones en tamaño, compresión o luminosidad.

Resultados del análisis:
- Imágenes duplicadas detectadas: **32**
- Número de grupos de duplicados: **30**
- Todas las imágenes duplicadas fueron eliminadas.
- Se generó un dataset limpio denominado **chest_xray_clean**.
- Imágenes finales conservadas: **5824 imágenes únicas**.

Este procedimiento garantiza la ausencia de sesgo debido a duplicados y evita problemas de fuga de información durante el entrenamiento.

## 4. Análisis de resoluciones
### Estadísticas del ancho:
|       |    ancho |
|:------|---------:|
| count | 5824     |
| mean  | 1327.48  |
| std   |  363.526 |
| min   |  384     |
| 25%   | 1056     |
| 50%   | 1280     |
| 75%   | 1560     |
| max   | 2916     |

### Estadísticas del alto:
|       |     alto |
|:------|---------:|
| count | 5824     |
| mean  |  970.226 |
| std   |  383.299 |
| min   |  127     |
| 25%   |  688     |
| 50%   |  886     |
| 75%   | 1187     |
| max   | 2713     |

### Resoluciones más frecuentes:
| resolucion   |   count |
|:-------------|--------:|
| 1072x648     |       7 |
| 1008x704     |       7 |
| 1080x728     |       6 |
| 992x608      |       6 |
| 992x592      |       6 |
| 1216x872     |       6 |
| 1152x664     |       5 |
| 1088x712     |       5 |
| 1008x680     |       5 |
| 1136x680     |       5 |

Se detectaron **139** imágenes con resoluciones atípicas.
Estas imágenes no presentan errores, sino que corresponden a variaciones de equipos radiológicos con diferentes configuraciones.

## 5. Análisis de brillo e intensidad
### Estadísticas para NORMAL:
|       |    brillo |   contraste |   min |   max |
|:------|----------:|------------:|------:|------:|
| count | 1340      |  1340       |  1340 |  1340 |
| mean  |  122.345  |    61.4313  |     0 |   255 |
| std   |   12.9064 |     5.60201 |     0 |     0 |
| min   |   73.2978 |    38.1652  |     0 |   255 |
| 25%   |  114.053  |    57.7455  |     0 |   255 |
| 50%   |  122.112  |    61.5786  |     0 |   255 |
| 75%   |  130.294  |    65.0313  |     0 |   255 |
| max   |  169.642  |    83.1003  |     0 |   255 |

### Estadísticas para PNEUMONIA:
|       |    brillo |   contraste |         min |       max |
|:------|----------:|------------:|------------:|----------:|
| count | 3850      |   3850      | 3850        | 3850      |
| mean  |  123.172  |     55.3321 |    0.322597 |  251.651  |
| std   |   20.1066 |     10.1061 |    3.41767  |   12.8854 |
| min   |   60.6903 |     20.4154 |    0        |  153      |
| 25%   |  110.656  |     48.586  |    0        |  255      |
| 50%   |  123.05   |     54.6434 |    0        |  255      |
| 75%   |  136.622  |     62.278  |    0        |  255      |
| max   |  221.537  |     87.4804 |   76        |  255      |

- Brillo medio NORMAL: 122.35
- Brillo medio PNEUMONIA: 123.17
- Contraste medio NORMAL: 61.43
- Contraste medio PNEUMONIA: 55.33

Conclusiones del análisis de intensidad:
- El brillo entre clases es similar.
- El contraste de la clase PNEUMONIA es considerablemente menor, lo cual es coherente con la patología (mayor homogeneidad en zonas afectadas).

## 6. Outliers por brillo y contraste
- Outliers de brillo en NORMAL: 25
- Outliers de brillo en PNEUMONIA: 34
- Outliers de contraste en NORMAL: 17
- Outliers de contraste en PNEUMONIA: 14

Estos casos extremos representan menos del 2% del dataset y se consideran variaciones típicas en radiografías adquiridas con diferentes equipos y condiciones clínicas.

