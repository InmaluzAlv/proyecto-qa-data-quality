import pytest
import pandas as pd

# Cargar el dataset antes de iniciar las pruebas
@pytest.fixture(scope="module")
def dataset():
    try:
        # Leemos el archivo CSV usando Pandas
        df = pd.read_csv("datos_compras.csv")
        return df
    except FileNotFoundError:
        pytest.fail("Error Crítico: El archivo datos_compras.csv no existe.")

# Caso de Prueba 1: Validación de Completitud (No permitir nulos en columnas críticas)
def test_calidad_no_nulos_en_id_y_nombre(dataset):
    print("\n[QA INFO] Validando que no existan valores nulos en columnas clave...")
    
    # Verificamos si hay nulos en 'id_usuario' o 'nombre'
    nulos_id = dataset['id_usuario'].isnull().sum()
    nulos_nombre = dataset['nombre'].isnull().sum()
    
    assert nulos_id == 0, f"Error de Completitud: Se encontraron {nulos_id} IDs vacíos."
    assert nulos_nombre == 0, f"Error de Completitud: Se encontraron {nulos_nombre} Nombres vacíos."
    print("[QA PASS] Completitud verificada: IDs y Nombres están 100% poblados.")

# Caso de Prueba 2: Validación de Unicidad (No permitir filas duplicadas)
def test_calidad_no_registros_duplicados(dataset):
    print("\n[QA INFO] Auditando el set de datos en busca de registros duplicados...")
    
    # Contamos cuántas filas están exactamente repetidas
    total_duplicados = dataset.duplicated().sum()
    
    # Aserción: Esperamos que los duplicados sean 0
    assert total_duplicados == 0, f"Error de Unicidad: Se detectaron {total_duplicados} filas idénticas repetidas en el archivo."
    print("[QA PASS] Unicidad verificada: No existen registros duplicados.")

# Caso de Prueba 3: Validación de Consistencia de Negocio (Precios no negativos)
def test_calidad_valores_gastados_validos(dataset):
    print("\n[QA INFO] Validando consistencia financiera (Montos de compra)...")
    
    # Buscamos si hay algún valor menor a 0 en la columna de dinero
    valores_negativos = dataset[dataset['total_gastado'] < 0]
    total_errores = len(valores_negativos)
    
    assert total_errores == 0, f"Error de Consistencia: Se encontraron {total_errores} compras con montos negativos (valores inválidos)."
    print("[QA PASS] Consistencia financiera verificada: Todos los montos son mayores o iguales a cero.")
