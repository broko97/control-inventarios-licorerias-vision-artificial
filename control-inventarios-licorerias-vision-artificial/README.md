# Sistema inteligente de control de inventarios para licorerías mediante visión artificial

Repositorio de seguimiento del anteproyecto de investigación (Seminario de Investigación, Ingeniería de Sistemas,
Fundación Universitaria Los Libertadores). Aquí se publican el cronograma, el diagrama de Gantt, el seguimiento
semanal del avance, los scripts y la documentación necesarios para replicar el estudio.

**Autor:** Oscar Heli Baez Martin

## Objetivo general

Desarrollar un sistema inteligente de control de inventarios para licorerías, usando modelos de detección de objetos y
técnicas de decodificación de códigos de barras y QR, para automatizar el registro de entradas y salidas de botellas en
tiempo real y reducir las discrepancias entre el inventario registrado y el stock físico.

## Objetivos específicos

1. **OE1.** Recopilar un conjunto de imágenes de botellas de licor.
2. **OE2.** Entrenar un modelo de reconocimiento visual mediante aprendizaje supervisado.
3. **OE3.** Evaluar el rendimiento del modelo con métricas cuantitativas.
4. **OE4.** Implementar un prototipo funcional conectado a una base de datos relacional.
5. **OE5.** Comparar la exactitud del sistema híbrido frente a la lectura tradicional de códigos.

## Cronograma (diagrama de Gantt)

```mermaid
gantt
    title Cronograma de 16 semanas (01 feb 2027 a 21 may 2027)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    section OE1 Recopilar imágenes
    Selección de referencias y protocolo :a1, 2027-02-01, 2027-02-05
    Captura de imágenes propias :a2, 2027-02-08, 2027-02-19
    Repositorios abiertos y etiquetado :a3, 2027-02-15, 2027-02-26
    section OE2 Entrenar el modelo
    Entrenamiento del modelo base :a4, 2027-03-01, 2027-03-12
    Ajuste y selección del modelo final :a5, 2027-03-15, 2027-03-26
    section OE3 Evaluar el modelo
    Programación de métricas :a6, 2027-03-22, 2027-04-02
    Evaluación y análisis de errores :a7, 2027-03-29, 2027-04-09
    section OE4 Implementar el prototipo
    Esquema relacional y captura en tiempo real :a8, 2027-03-29, 2027-04-09
    Integración y pruebas del prototipo :a9, 2027-04-12, 2027-04-23
    section OE5 Comparar con la lectura tradicional
    Pruebas experimentales (1.200 pasadas) :a10, 2027-04-19, 2027-05-07
    Análisis estadístico y comparación :a11, 2027-05-03, 2027-05-14
    section Cierre
    Informe final, repositorio y sustentación :a12, 2027-05-10, 2027-05-21
```

Imagen estática: [`docs/cronograma_gantt.png`](docs/cronograma_gantt.png). Las fechas parten del supuesto de que la
ejecución inicia el lunes 01 feb 2027; si cambia, edita las fechas en `CRONOGRAMA.csv`,
`SEGUIMIENTO_SEMANAL.csv` y en el bloque Mermaid de arriba.

## Seguimiento semanal

| Semana | Fechas | Fase | Meta de la semana | Indicador de avance | Planeado (%) | Real (%) |
|:--:|:--|:--:|:--|:--|:--:|:--:|
| S1 | 01 feb – 05 feb | OE1 | Protocolo de captura y escenario controlado listos | 20 referencias seleccionadas; 1 protocolo aprobado | 5 | |
| S2 | 08 feb – 12 feb | OE1 | Captura inicial de imágenes de botellas físicas | ≥ 1.000 imágenes propias | 11 | |
| S3 | 15 feb – 19 feb | OE1 | Captura propia completa y selección de repositorios abiertos | ≥ 2.000 imágenes propias | 17 | |
| S4 | 22 feb – 26 feb | OE1 | Etiquetado y partición del conjunto de datos | ≥ 3.000 imágenes etiquetadas; 10 % de etiquetas revisadas | 24 | |
| S5 | 01 mar – 05 mar | OE2 | Modelo base entrenado y línea base de desempeño | 1 modelo base; mAP@0,5 de referencia registrado | 30 | |
| S6 | 08 mar – 12 mar | OE2 | Entrenamiento con aumento de datos | mAP@0,5 ≥ 0,70 en validación | 36 | |
| S7 | 15 mar – 19 mar | OE2 | Ajuste de hiperparámetros | ≥ 5 configuraciones comparadas | 42 | |
| S8 | 22 mar – 26 mar | OE2/OE3 | Modelo final seleccionado; inicio del script de métricas | mAP@0,5 ≥ 0,85 (meta de diseño) | 49 | |
| S9 | 29 mar – 02 abr | OE3/OE4 | Script de métricas verificado; esquema relacional diseñado | ≥ 3 tablas (productos, existencias, movimientos) | 55 | |
| S10 | 05 abr – 09 abr | OE3/OE4 | Informe de rendimiento; módulo de captura en tiempo real | 1 informe de métricas por condición | 62 | |
| S11 | 12 abr – 16 abr | OE4 | Integración de detección, decodificación y base de datos | 50 pasadas de prueba con registro verificado | 69 | |
| S12 | 19 abr – 23 abr | OE4/OE5 | Prototipo validado; inicio de las pruebas experimentales | Latencia media ≤ 2 s; ≥ 200 pasadas | 76 | |
| S13 | 26 abr – 30 abr | OE5 | Pruebas experimentales en curso | ≥ 800 pasadas acumuladas de 1.200 | 83 | |
| S14 | 03 may – 07 may | OE5 | Pruebas completas; inicio del análisis | 1.200 pasadas registradas con ambos métodos | 90 | |
| S15 | 10 may – 14 may | OE5/CIE | Análisis estadístico y redacción de resultados | McNemar e IC 95 % calculados; 1 informe comparativo | 96 | |
| S16 | 17 may – 21 may | CIE | Entrega del documento final y sustentación | Documento final; repositorio v1.0 | 100 | |

La columna **Real (%)** se llena cada viernes en `SEGUIMIENTO_SEMANAL.csv` (columna `avance_acumulado_real`).

![Avance planeado](docs/avance_semanal.png)

### Indicadores

- **Avance acumulado (%)**: suma del peso de los entregables completados; se compara con el planeado.
- **Índice de cumplimiento semanal (ICS)** = entregables completados ÷ entregables planeados × 100.
- **Desviación del cronograma**: semanas entre la fecha planeada y la real de cada hito.
- Regla de revisión: si el ICS es menor de 80 % durante dos semanas seguidas, se revisa el cronograma con el director.

## Cómo registrar el avance

1. Abre `SEGUIMIENTO_SEMANAL.csv` (Excel o LibreOffice) y completa `avance_acumulado_real`, `estado`
   (`pendiente`, `en curso`, `completado`) y `observaciones`.
2. Ejecuta `python scripts/avance.py` para ver el resumen y regenerar `docs/avance_semanal.png`.
3. Haz commit y push con un mensaje como `Semana 3: 2.000 imágenes capturadas`.

## Estructura del repositorio

```
control-inventarios-licorerias-vision-artificial/
├── README.md
├── CRONOGRAMA.csv
├── SEGUIMIENTO_SEMANAL.csv
├── docs/                  # figuras del cronograma y del avance
├── data/                  # conjunto de imágenes (ver data/README.md)
├── notebooks/             # entrenamiento y evaluación
├── src/                   # prototipo (captura, detección, decodificación, base de datos)
├── models/                # pesos del modelo (no se versionan)
└── scripts/avance.py      # resumen y gráfico del avance semanal
```

## Cómo publicar este repositorio en GitHub

1. En GitHub, crea un repositorio nuevo llamado `control-inventarios-licorerias-vision-artificial` (público, **sin** README ni .gitignore).
2. En esta carpeta ejecuta:

```bash
git init
git add .
git commit -m "Estructura inicial del proyecto y cronograma"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/control-inventarios-licorerias-vision-artificial.git
git push -u origin main
```

3. Copia la dirección del repositorio y pégala en la sección 8.3 del documento del anteproyecto.

## Licencia

Pendiente de definir por el autor (por ejemplo MIT para el código y CC BY 4.0 para los datos y la documentación).
