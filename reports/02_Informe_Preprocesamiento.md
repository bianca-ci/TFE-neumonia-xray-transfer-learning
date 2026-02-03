# INFORME DE PREPROCESAMIENTO DEL DATASET
## Dataset: Chest X-Ray Images (Pneumonia)
Notebook: 02_Preprocesamiento.ipynb

Este informe resume las operaciones de preprocesamiento aplicadas al dataset, las decisiones metodológicas adoptadas y los elementos resultantes que se utilizarán en la fase de entrenamiento y comparativa de modelos.

## 1. Operaciones realizadas

- Verificación y carga del dataset limpio sin duplicados (`chest_xray_clean`).
- Generación de una nueva partición estratificada **70/15/15** (train/val/test).
- Validación del número de imágenes por clase y conjunto.
- Reescalado uniforme de las imágenes a resolución estándar (224×224).
- Normalización de valores de píxel al rango [0, 1].
- Configuración de técnicas de **data augmentation** para el conjunto de entrenamiento.
- Creación de generadores de datos para train, validation y test.
- Cálculo de **class_weight** para compensar el desbalance de clases.

## 2. Distribución final del dataset

| Conjunto | NORMAL | PNEUMONIA |
|---------|--------|-----------|
| Train | 1105 | 2971 |
| Validation | 237 | 637 |
| Test | 237 | 637 |

## 3. Variables y artefactos disponibles para el entrenamiento

Los siguientes elementos quedan definidos y listos para ser utilizados en los notebooks de entrenamiento de los modelos:

- `NEW_SPLIT`: ruta al dataset particionado (70/15/15).
- `IMG_SIZE`: tamaño de entrada de las imágenes (224×224).
- `BATCH_SIZE`: tamaño de lote (32).
- `train_generator`: generador de entrenamiento con data augmentation.
- `val_generator`: generador de validación sin augmentation.
- `test_generator`: generador de prueba sin augmentation.
- `class_weight`: pesos de clase calculados para NORMAL y PNEUMONIA.

Estos elementos garantizan que todos los modelos se entrenen bajo las mismas condiciones de datos, asegurando una comparativa justa y reproducible.

## 4. Conclusión

El pipeline de preprocesamiento definido proporciona una base sólida y homogénea para la fase de entrenamiento de modelos de Deep Learning mediante transfer learning. Las decisiones adoptadas están directamente justificadas por los resultados del análisis exploratorio (Notebook 01) y permiten aislar el impacto de la arquitectura del modelo en la comparativa de resultados.

