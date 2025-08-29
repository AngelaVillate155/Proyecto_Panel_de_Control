import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

Cantidad_Datos = 500

# Configurar semilla para reproducibilidad
np.random.seed(42)
random.seed(42)

# Definir listas de opciones
proveedores = ['P&G', 'James Group', 'NutriLac', 'Samsung', 'Laikas', 'Sabritones', 'Plasticos SA']
productos = ['Limpieza', 'Comestibles', 'Electrodomesticos', 'Jardineria', 'Mascotas', 'Desechables', 'Utileria']
ubicaciones = ['Bogota', 'Medellin', 'Cali', 'Cartagena', 'Pererira', 'Tunja', 'Pasto']
estatus_options = ['Entregado', 'En tránsito', 'Retrasado', 'Cancelado']
si_no = ['Si', 'No']

datos = []
for i in range(1, Cantidad_Datos + 1):


    id_orden = f"ORD_{i:03d}"
    proveedor = random.choice(proveedores)
    producto = random.choice(productos)
    ubicacion = random.choice(ubicaciones)
    
    # Fechas
    fecha_orden = datetime(2024, random.randint(1, 12), random.randint(1, 28))
    dias_entrega = random.randint(1, 30)
    fecha_entrega_prevista = fecha_orden + timedelta(days=dias_entrega)
    
    # Estatus y lógica relacionada
    estatus = random.choice(estatus_options)
    
    if estatus == 'Entregado':
        retraso_dias = max(0, random.randint(-5, 5))
        fecha_entrega_real = fecha_entrega_prevista + timedelta(days=retraso_dias)
        a_tiempo = 'Si' if retraso_dias <= 0 else 'No'
        retrasado = 'No' if retraso_dias <= 0 else 'Si'
    elif estatus == 'En tránsito':
        retraso_dias = random.randint(0, 10)
        fecha_entrega_real = None
        a_tiempo = 'No' if retraso_dias > 3 else 'Si'
        retrasado = 'Si' if retraso_dias > 3 else 'No'
    elif estatus == 'Retrasado':
        retraso_dias = random.randint(5, 20)
        fecha_entrega_real = None
        a_tiempo = 'No'
        retrasado = 'Si'
    else:  # Cancelado
        retraso_dias = 0
        fecha_entrega_real = None
        a_tiempo = 'No'
        retrasado = 'No'
    
    # Cantidad y precios
    cantidad = random.randint(1, 100)
    precio_unidad = round(random.uniform(10.0, 500.0), 2)
    total = round(cantidad * precio_unidad, 2)
    
    # Fechas de actualización (más reciente que la fecha de orden)
    dias_desde_actualizacion = random.randint(0, (datetime.now() - fecha_orden).days)
    dia_actualizacion = fecha_orden + timedelta(days=dias_desde_actualizacion)
    
    # Prioridad y urgencia
    orden_prioritaria = random.choice(si_no)
    orden_urgente = 'Si' if orden_prioritaria == 'Si' and random.random() > 0.7 else 'No'
    
    datos.append([
        id_orden, proveedor, producto, ubicacion, fecha_orden,
        fecha_entrega_real if fecha_entrega_real else fecha_entrega_prevista,
        estatus, cantidad, precio_unidad, total, retraso_dias,
        a_tiempo, dia_actualizacion, orden_prioritaria, retrasado, orden_urgente
    ])

# Crear DataFrame
columnas = [
    'ID_Orden', 'Proveedor', 'Producto', 'Ubicacion', 'Fecha_Orden',
    'Fecha_Entrega', 'Estatus', 'Cantidad', 'Precio_Unidad', 'Total',
    'Retraso_Dias', 'A_Tiempo', 'Dia_Actualizacion', 'Orden_Prioritaria',
    'Retrasado', 'Orden_Urgente'
]

df = pd.DataFrame(datos, columns=columnas)

# Guardar en Excel
df.to_excel('datos_cadena_suministro.xlsx', index=False, engine='openpyxl')

print("Archivo Excel generado exitosamente: 'datos_cadena_suministro.xlsx'")
print(f"Total de registros: {len(df)}")
print("\nPrimeras 5 filas:")
print(df.head())