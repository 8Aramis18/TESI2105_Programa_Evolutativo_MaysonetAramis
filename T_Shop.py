# ==============================================================================
# TESI 2105 - Programación Orientada a Objetos
# Sistema de Gestión de Inventario de Prendas - Versión 4.0
# Incorpora: Arreglos (Listas), Recorridos y Operaciones de Cadenas
# ==============================================================================

# 1. CONSTANTES
PRECIO_UNITARIO = 25.0
COSTO_UNITARIO = 10.0


# 2. FUNCIONES DE LÓGICA Y CÁLCULOS
def calcular_precio_ajustado(talla, precio_base):
    """Calcula el precio unitario aplicando ajustes según la talla."""
    # Normalización del string de entrada
    talla_clean = talla.strip().upper()
    
    if talla_clean == "XL":
        print("  -> [Aviso] Se aplicó un recargo del 10% por talla especial (XL).")
        return precio_base * 1.10
    elif talla_clean == "S":
        print("  -> [Aviso] Se aplicó un descuento del 5% para talla S.")
        return precio_base * 0.95
    else:
        return precio_base


def calcular_metricas_prenda(cantidad, precio_unitario, costo_unitario):
    """Realiza los cálculos financieros para un lote de prendas."""
    total_venta = cantidad * precio_unitario
    costo_total = cantidad * costo_unitario
    ganancia_neta = total_venta - costo_total
    return total_venta, costo_total, ganancia_neta


def obtener_evaluacion_rentabilidad(ganancia_neta):
    """Devuelve el estado de rentabilidad según la ganancia obtenida."""
    if ganancia_neta > 50:
        return "Estado: Producto de alta rentabilidad."
    elif ganancia_neta > 0:
        return "Estado: Producto con margen moderado."
    else:
        return "Estado: Alerta, no genera margen significativo."


# 3. FUNCIONES DE SALIDA Y PROCESAMIENTO DE COLECCIONES
def mostrar_resumen_prenda(prenda):
    """Muestra el desglose individual de una prenda registrada."""
    print(f"\n--- RESUMEN DE LA PRENDA: {prenda['nombre'].upper()} ---")
    print(f"Producto: {prenda['nombre']} (Talla: {prenda['talla']})")
    print(f"Longitud del nombre: {len(prenda['nombre'])} caracteres")
    print(f"Cantidad registrada: {prenda['cantidad']} unidades")
    print(f"Precio unitario aplicado: ${round(prenda['precio_ajustado'], 2)}")
    print(f"Total en ventas esperadas: ${round(prenda['total_venta'], 2)}")
    print(f"Costo total de adquisición: ${round(prenda['costo_total'], 2)}")
    print(f"Ganancia estimada: ${round(prenda['ganancia_neta'], 2)}")
    print(obtener_evaluacion_rentabilidad(prenda['ganancia_neta']))


def mostrar_resumen_general(inventario):
    """Recorre el arreglo global de productos para generar el reporte consolidado."""
    total_ventas_global = 0.0
    total_ganancias_global = 0.0
    
    print("\n" + "=" * 50)
    print("       RESUMEN GENERAL DEL INVENTARIO (v4.0)")
    print("=" * 50)
    
    if len(inventario) == 0:
        print("No se registraron prendas en esta sesión.")
        return

    # Recorrido del arreglo mediante ciclo for
    print(f"Total de prendas registradas: {len(inventario)}\n")
    for idx, prenda in enumerate(inventario, start=1):
        total_ventas_global += prenda['total_venta']
        total_ganancias_global += prenda['ganancia_neta']
        
        # Búsqueda de patrón dentro del texto (cadena)
        etiqueta_especial = " [EDICIÓN ESPECIAL]" if "ESPECIAL" in prenda['nombre'].upper() else ""
        print(f"{idx}. {prenda['nombre']} ({prenda['talla']}) {etiqueta_especial}")
        print(f"   Ventas: ${round(prenda['total_venta'], 2)} | Ganancia: ${round(prenda['ganancia_neta'], 2)}")
    
    print("-" * 50)
    print(f"Total global estimado en ventas:   ${round(total_ventas_global, 2)}")
    print(f"Total global estimado en ganancias: ${round(total_ganancias_global, 2)}")
    print("==================================================")
    print("¡Programa finalizado con éxito!")


# 4. FUNCIÓN PRINCIPAL (FLUJO DEL PROGRAMA)
def main():
    # Arreglo/Lista para guardar todas las prendas registradas
    inventario = []
    continuar = "si"

    while continuar.lower().strip() == "si":
        print("\n--- REGISTRO DE NUEVA PRENDA ---")
        nombre_prenda = input("Ingresa el nombre de la prenda: ").strip()
        talla = input("Ingresa la talla (S/M/L/XL): ").upper().strip()
        
        # Validación básica de entrada numérica
        try:
            cantidad = int(input("Ingresa la cantidad comprada: "))
        except ValueError:
            print("Error: Ingresa un número entero válido para la cantidad.")
            continue

        # Procesamiento mediante funciones
        precio_ajustado = calcular_precio_ajustado(talla, PRECIO_UNITARIO)
        total_venta, costo_total, ganancia_neta = calcular_metricas_prenda(
            cantidad, precio_ajustado, COSTO_UNITARIO
        )

        # Creación de estructura del elemento y adición al arreglo
        prenda_actual = {
            "nombre": nombre_prenda,
            "talla": talla,
            "cantidad": cantidad,
            "precio_ajustado": precio_ajustado,
            "total_venta": total_venta,
            "costo_total": costo_total,
            "ganancia_neta": ganancia_neta
        }
        
        inventario.append(prenda_actual)

        # Mostrar resultados individuales
        mostrar_resumen_prenda(prenda_actual)

        continuar = input("\n¿Deseas registrar otra prenda? (si/no): ")

    # Mostrar reporte final recorriendo la lista
    mostrar_resumen_general(inventario)


# Ejecución del programa
if __name__ == "__main__":
    main()