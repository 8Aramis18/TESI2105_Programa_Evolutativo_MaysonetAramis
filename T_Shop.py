# ==============================================================================
# TESI 2105 - Programación Orientada a Objetos
# PROYECTO FINAL - Sistema de Gestión de Inventario de Ropa (Versión Final)
# Aplica: Clases, Objetos, Encapsulación, Herencia, Polimorfismo y Excepciones
# ==============================================================================

class Prenda:
    """Clase base que representa una prenda de vestir en el inventario."""
    PRECIO_BASE = 25.0
    COSTO_BASE = 10.0

    def __init__(self, nombre, talla, cantidad):
        # Atributos encapsulados (protegidos con _)
        self._nombre = nombre.strip()
        self._talla = talla.strip().upper()
        self._cantidad = cantidad
        self._precio_unitario = self._calcular_precio_ajustado()

    def _calcular_precio_ajustado(self):
        """Método interno que ajusta el precio según la talla."""
        if self._talla == "XL":
            return self.PRECIO_BASE * 1.10  # 10% recargo
        elif self._talla == "S":
            return self.PRECIO_BASE * 0.95  # 5% descuento
        return self.PRECIO_BASE

    def calcular_venta_total(self):
        return self._cantidad * self._precio_unitario

    def calcular_costo_total(self):
        return self._cantidad * self.COSTO_BASE

    def calcular_ganancia_neta(self):
        return self.calcular_venta_total() - self.calcular_costo_total()

    def evaluar_rentabilidad(self):
        ganancia = self.calcular_ganancia_neta()
        if ganancia > 50:
            return "Alta rentabilidad"
        elif ganancia > 0:
            return "Margen moderado"
        return "Alerta: Sin margen significativo"

    def mostrar_detalle(self):
        """Imprime la ficha técnica de la prenda."""
        print(f"\n--- FICHA DE PRENDA: {self._nombre.upper()} ---")
        print(f"Talla: {self._talla} | Cantidad: {self._cantidad} uds.")
        print(f"Precio unitario aplicado: ${self._precio_unitario:.2f}")
        print(f"Ventas esperadas: ${self.calcular_venta_total():.2f}")
        print(f"Costo adquisición: ${self.calcular_costo_total():.2f}")
        print(f"Ganancia estimada: ${self.calcular_ganancia_neta():.2f}")
        print(f"Estado: {self.evaluar_rentabilidad()}")


class PrendaEdicionEspecial(Prenda):
    """Subclase que hereda de Prenda para artículos exclusivos o de temporada."""
    def __init__(self, nombre, talla, cantidad, coleccion):
        super().__init__(nombre, talla, cantidad)
        self._coleccion = coleccion.strip()
        # Recargo adicional del 15% por ser edición especial
        self._precio_unitario *= 1.15

    # Polimorfismo: sobrescribimos el método mostrar_detalle
    def mostrar_detalle(self):
        super().mostrar_detalle()
        print(f"Categoría: EDICIÓN ESPECIAL (Colección: {self._coleccion})")


class GestorInventario:
    """Clase encargada de administrar la colección de prendas y reportes."""
    def __init__(self):
        self._lista_prendas = []

    def agregar_prenda(self, prenda):
        self._lista_prendas.append(prenda)

    def generar_reporte_general(self):
        print("\n" + "=" * 52)
        print("      REPORTE GLOBAL DE INVENTARIO (FINAL)")
        print("=" * 52)

        if not self._lista_prendas:
            print("No hay prendas registradas en el sistema.")
            return

        ventas_totales = sum(p.calcular_venta_total() for p in self._lista_prendas)
        ganancias_totales = sum(p.calcular_ganancia_neta() for p in self._lista_prendas)

        for i, prenda in enumerate(self._lista_prendas, start=1):
            print(f"{i}. {prenda._nombre} (Talla {prenda._talla}) -> Ganancia: ${prenda.calcular_ganancia_neta():.2f}")

        print("-" * 52)
        print(f"Total de lotes registrados: {len(self._lista_prendas)}")
        print(f"Ventas globales esperadas:  ${ventas_totales:.2f}")
        print(f"Ganancia neta global:       ${ganancias_totales:.2f}")
        print("=" * 52)


# ==============================================================================
# FUNCIONES DE VALIDACIÓN Y FLUJO PRINCIPAL (SEGURIDAD Y MANEJO DE ERRORES)
# ==============================================================================
def pedir_texto_valido(mensaje):
    """Evita que el usuario deje campos de texto vacíos."""
    while True:
        dato = input(mensaje).strip()
        if dato:
            return dato
        print("Error: Este campo no puede quedar vacío. Inténtalo de nuevo.")


def pedir_talla_valida():
    """Valida que la talla sea únicamente S, M, L o XL."""
    tallas_permitidas = ["S", "M", "L", "XL"]
    while True:
        talla = input("Ingresa la talla (S/M/L/XL): ").strip().upper()
        if talla in tallas_permitidas:
            return talla
        print("Error: Talla no válida. Elige entre S, M, L o XL.")


def pedir_cantidad_valida():
    """Usa manejo de excepciones para asegurar un número entero positivo."""
    while True:
        try:
            cantidad = int(input("Ingresa la cantidad en inventario: "))
            if cantidad > 0:
                return cantidad
            print("Error: La cantidad debe ser mayor a cero.")
        except ValueError:
            print("Error: Debes ingresar un número entero válido (ej. 10).")


def main():
    gestor = GestorInventario()
    print("=== SISTEMA DE INVENTARIO DE ROPA (POO) ===")

    while True:
        print("\n--- Nuevo Registro ---")
        nombre = pedir_texto_valido("Nombre de la prenda: ")
        talla = pedir_talla_valida()
        cantidad = pedir_cantidad_valida()

        es_especial = input("¿Es edición especial? (si/no): ").strip().lower()
        if es_especial == "si":
            coleccion = pedir_texto_valido("Nombre de la colección: ")
            prenda = PrendaEdicionEspecial(nombre, talla, cantidad, coleccion)
        else:
            prenda = Prenda(nombre, talla, cantidad)

        gestor.agregar_prenda(prenda)
        prenda.mostrar_detalle()

        continuar = input("\n¿Deseas registrar otra prenda? (si/no): ").strip().lower()
        if continuar != "si":
            break

    gestor.generar_reporte_general()
    print("Programa finalizado de forma segura.")


if __name__ == "__main__":
    main()