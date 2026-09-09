# 1. CONSTANTES
PRECIO_UNITARIO = 25.0
COSTO_UNITARIO = 10.0


# 2. FUNCIONES DE LÓGICA Y CÁLCULOS
def calcular_precio_ajustado(talla, precio_base):
    """Calcula el precio unitario según la talla aplicada."""
    if talla == "XL":
        print("-> Se aplicó un recargo del 10% por talla especial (XL).")
        return precio_base * 1.10
    elif talla == "S":
        print("-> Se aplicó un descuento del 5% para talla S.")
        return precio_base * 0.95
    else:
        return precio_base


def calcular_metricas_prenda(cantidad, precio_unitario, costo_unitario):
    """Realiza los cálculos financieros para una prenda."""
    total_venta = cantidad * precio_unitario
    costo_total = cantidad * costo_unitario
    ganancia_neta = total_venta - costo_total
    return total_venta, costo_total, ganancia_neta


def obtener_evaluacion_rentabilidad(ganancia_neta):
    """Devuelve el estado de rentabilidad según la ganancia."""
    if ganancia_neta > 50:
        return "Estado: Producto de alta rentabilidad."
    elif ganancia_neta > 0:
        return "Estado: Producto con margen moderado."
    else:
        return "Estado: Alerta, no genera margen significativo."


# 3. FUNCIONES DE SALIDA (MOSTRAR DATOS)
def mostrar_resumen_prenda(nombre, talla, cantidad, precio, venta, costo, ganancia):
    """Muestra el desglose individual de la prenda registrada."""
    print("\n--- RESUMEN DE LA PRENDA ---")
    print("Producto:", nombre, f"(Talla: {talla})")
    print("Cantidad registrada:", cantidad, "unidades")
    print("Precio unitario aplicado: $", round(precio, 2))
    print("Total en ventas esperadas: $", round(venta, 2))
    print("Costo total de adquisición: $", round(costo, 2))
    print("Ganancia estimada: $", round(ganancia, 2))
    print(obtener_evaluacion_rentabilidad(ganancia))


def mostrar_resumen_general(total_ventas, total_ganancias):
    """Muestra el reporte global al finalizar el programa."""
    print("\n====================================")
    print("   RESUMEN GENERAL DEL INVENTARIO   ")
    print("====================================")
    print("Total global en ventas: $", round(total_ventas, 2))
    print("Total global estimado en ganancias: $", round(total_ganancias, 2))
    print("¡Programa finalizado con éxito!")


# 4. FUNCIÓN PRINCIPAL (FLUJO DEL PROGRAMA)
def main():
    total_ventas_acumulado = 0.0
    total_ganancias_acumulado = 0.0
    continuar = "si"

    while continuar.lower() == "si":
        print("\n--- REGISTRO DE NUEVA PRENDA ---")
        nombre_prenda = input("Ingresa el nombre de la prenda: ")
        talla = input("Ingresa la talla (S/M/L/XL): ").upper()
        cantidad = int(input("Ingresa la cantidad comprada: "))

        # Procesamiento mediante funciones
        precio_ajustado = calcular_precio_ajustado(talla, PRECIO_UNITARIO)
        total_venta, costo_total, ganancia_neta = calcular_metricas_prenda(
            cantidad, precio_ajustado, COSTO_UNITARIO
        )

        # Acumular totales
        total_ventas_acumulado += total_venta
        total_ganancias_acumulado += ganancia_neta

        # Mostrar resultados de la prenda
        mostrar_resumen_prenda(
            nombre_prenda, talla, cantidad, precio_ajustado,
            total_venta, costo_total, ganancia_neta
        )

        continuar = input("\n¿Deseas registrar otra prenda? (si/no): ")

    # Mostrar reporte final
    mostrar_resumen_general(total_ventas_acumulado, total_ganancias_acumulado)


# Ejecución del programa
if __name__ == "__main__":
    main()
