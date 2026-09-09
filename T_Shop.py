# 1. CONSTANTES
PRECIO_UNITARIO = 25.0
COSTO_UNITARIO = 10.0

# Inicialización de acumuladores para el ciclo
total_ventas_acumulado = 0.0
total_ganancias_acumulado = 0.0

# 2. CICLO REPETITIVO (while)
continuar = "si"

while continuar.lower() == "si":
    print("\n--- REGISTRO DE NUEVA PRENDA ---")
    nombre_prenda = input("Ingresa el nombre de la prenda: ")
    talla = input("Ingresa la talla (S/M/L/XL): ").upper()
    cantidad = int(input("Ingresa la cantidad comprada: "))

    # 3. ESTRUCTURA SELECTIVA (if/elif/else) - Ajuste de precio por talla
    if talla == "XL":
        precio_ajustado = PRECIO_UNITARIO * 1.10  # Recargo del 10% para talla XL
        print("-> Se aplicó un recargo del 10% por talla especial (XL).")
    elif talla == "S":
        precio_ajustado = PRECIO_UNITARIO * 0.95  # Descuento del 5% para talla S
        print("-> Se aplicó un descuento del 5% para talla S.")
    else:
        precio_ajustado = PRECIO_UNITARIO

    # 4. CÁLCULOS
    total_venta = cantidad * precio_ajustado
    costo_total = cantidad * COSTO_UNITARIO
    ganancia_neta = total_venta - costo_total

    # Acumular totales globales
    total_ventas_acumulado += total_venta
    total_ganancias_acumulado += ganancia_neta

    # 5. SALIDA DE DATOS Y DECISIÓN
    print("\n--- RESUMEN DE LA PRENDA ---")
    print("Producto:", nombre_prenda, f"(Talla: {talla})")
    print("Cantidad registrada:", cantidad, "unidades")
    print("Precio unitario aplicado: $", round(precio_ajustado, 2))
    print("Total en ventas esperadas: $", round(total_venta, 2))
    print("Costo total de adquisición: $", round(costo_total, 2))
    print("Ganancia estimada: $", round(ganancia_neta, 2))

    # Evaluación de utilidad del producto
    if ganancia_neta > 50:
        print("Estado: Producto de alta rentabilidad.")
    elif ganancia_neta > 0:
        print("Estado: Producto con margen moderado.")
    else:
        print("Estado: Alerta, no genera margen significativo.")

    # Condición de salida clara del ciclo
    continuar = input("\n¿Deseas registrar otra prenda? (si/no): ")

# RESUMEN FINAL DEL PROGRAMA
print("\n====================================")
print("   RESUMEN GENERAL DEL INVENTARIO   ")
print("====================================")
print("Total global en ventas: $", round(total_ventas_acumulado, 2))
print("Total global estimado en ganancias: $", round(total_ganancias_acumulado, 2))
print("¡Programa finalizado con éxito!")
