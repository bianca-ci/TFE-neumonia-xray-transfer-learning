# TFM – Clasificación de Neumonía en Radiografías de Tórax mediante Transfer Learning

Este repositorio contiene el código desarrollado para el Trabajo Fin de Máster centrado en la clasificación automática de neumonía en radiografías de tórax utilizando técnicas de *Deep Learning* y *Transfer Learning*.

Se han evaluado distintas arquitecturas preentrenadas, entre ellas:
- MobileNetV2
- ResNet50
- EfficientNetB3

## Estructura del repositorio

- `notebooks/`: notebooks Jupyter empleados en las distintas fases del trabajo  
  (exploración de datos, preprocesamiento, entrenamiento de modelos y comparativas).
- `src/`: scripts reutilizables (por ejemplo, carga de datos y utilidades).
- `reports/`: informes intermedios generados a partir de los notebooks (EDA y preprocesamiento).

## Dataset

Por motivos de licencia y tamaño, **los conjuntos de datos no se incluyen en este repositorio**.

El trabajo utiliza el dataset **Chest X-Ray Images (Pneumonia)**, disponible públicamente en Kaggle:

https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia

Para reproducir los experimentos:
1. Descargar el dataset desde Kaggle.
2. Colocarlo en una ruta local o en Google Drive.
3. Ajustar las rutas de acceso en los notebooks según el entorno de ejecución.

> Nota: Los notebooks están preparados para ejecutarse en **Google Colab**, utilizando Google Drive como sistema de almacenamiento.  
> Si se ejecutan en local, es necesario sustituir las rutas de Google Drive por rutas locales equivalentes.

## Modelos entrenados

Por motivos de tamaño, **los modelos entrenados y los pesos (`.keras`, `.h5`) no se incluyen en este repositorio**.  
El código permite reproducir completamente el pipeline de entrenamiento a partir del dataset original.

## Reproducibilidad

El entorno de ejecución y las dependencias principales se describen en el archivo `requirements.txt`.

---

Este repositorio acompaña a la memoria del TFM, donde se detallan el contexto, la metodología, los resultados y el análisis de los modelos evaluados.
