# Data Quality & Integrity Automation Framework

Este proyecto presenta un framework de pruebas automatizadas especializado en **Data Quality Testing** (Pruebas de Calidad e Integridad de Datos) utilizando **Python**, **Pandas** y **PyTest**.

## 🛠️ Tecnologías y Herramientas
* **Lenguaje:** Python
* **Librería de Datos:** Pandas (Procesamiento y análisis de dataframes)
* **Framework de Pruebas:** PyTest
* **Reportabilidad:** PyTest-HTML (Generación de reportes de fallas interactivos)

## 📊 Reglas de Negocio e Integridad Auditadas
El framework inspecciona conjuntos de datos (datasets) e identifica registros corruptos mediante tres vectores de prueba automatizados:
1. **Completitud (`test_calidad_no_nulos_en_id_y_nombre`):** Garantiza que los campos de identificación crítica no contengan valores nulos o vacíos.
2. **Unicidad (`test_calidad_no_registros_duplicados`):** Detecta y aísla filas idénticas duplicadas que puedan inflar de forma falsa las métricas del negocio.
3. **Consistencia Financiera (`test_calidad_valores_gastados_validos`):** Valida que los montos económicos sigan reglas de negocio coherentes (valores mayores o iguales a cero).

## 📈 Análisis de Resultados
El script está diseñado para fallar controladamente (`FAILED`) al detectar anomalías, aislando con éxito en el reporte visual (`reporte_calidad_datos.html`) los registros duplicados y los montos negativos inyectados para la auditoría.
