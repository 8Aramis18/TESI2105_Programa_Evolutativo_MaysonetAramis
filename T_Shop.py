# 1. CONSTANTES (Costo y precio fijo de la prenda)
PRECIO_UNITARIO = 25.0
COSTO_UNITARIO = 10.0

# 2. ENTRADA DE DATOS
nombre_prenda = input("Ingresa el nombre de la prenda: ")
talla = input("Ingresa la talla (S/M/L): ")
cantidad = int(input("Ingresa la cantidad comprada: "))

# 3. TIPO DE DATOS (Verificación implícita por conversión)
# - nombre_prenda: str (texto)
# - talla: str (texto)
# - cantidad: int (entero)
# - PRECIO_UNITARIO y COSTO_UNITARIO: float (decimal)

# 4. CÁLCULOS
total_venta = cantidad * PRECIO_UNITARIO
costo_total = cantidad * COSTO_UNITARIO
ganancia_neta = total_venta - costo_total

# 5. SALIDA DE DATOS
print("\n--- RESUMEN DEL INVENTARIO ---")
print("Producto:", nombre_prenda, "(Talla:", talla + ")")
print("Cantidad registrada:", cantidad, "unidades")
print("Total en ventas esperadas: $", total_venta)
print("Costo total de adquisición: $", costo_total)
print("Ganancia estimada: $", ganancia_neta)
