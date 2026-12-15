# TESI2105_Programa_Evolutativo_MaysonetAramis
Programa: T Shop - Inventario de Ropa

Programa que Atiende: Si las personas no tienen una tienda de camisa cerca mi tienda esta abierta.

Usuario principal: Para el empleado, ayudar a dirigir a las personas.

Descripcion: Mi programa trata de una tienda de camisa o T Shop en donde se estara observando como se va a ir modificando.


 #Sistema de Gestion de Inventario de Ropa (Proyecto Final - TESI 2105)

 ##Autor
 Aramis J. Maysonet Andino

## Problema que atiende y Usuario Principal
 * **Problema:** Facilita el control de mercancia en una tienda de ropa, automatizando el calculo de precios ajustados por talla, costos de adquisicion, ganancias netas y rentabilidad.
 * **Usuario Principal:** Dueños o encargados de tiendas de ropa que necesitan llevar un registro ordenado y sin errores de su  inventario.

## Conceptos de POO Aplicados ('inventario_final.py')
* **Clases y Objetos:** 'Prenda', 'PrendaEdicionEspecial' y 'GestorInventario'.
* **Encapsulacion:** Atributos protegidos ('_nombre', '_talla', '_cantidad', '_precio_unitario') y metodos internos de calculo.
* **Herencia y Polimorfismo:** 'PrendaEdicionEspecial' hereda de 'Prenda', añade un recargo por exclusividad y sobrescribe el metodo 'mostrar_detalle()'.

## Seguridad y Pruebas Realizadas
* **Validaciones implementadas:** Bloqueo de campos de texto vacios, restricion de tallas validas ('S', 'M', 'L', 'XL') y control de excepciones ('try-except') para evitar caidas por cantidades negativas o letras en campos numericos.
* **Pruebas ejecutadas:** Se verifico el sistema ingresando prendas regulares, prendas edicion especial, tallas en minusculas/con espacios, cantidades negativas y texto en lugar de numeros; el programa manejo todos los casos sin detenerse.

## Requisitos e Intrucciones de Uso
* **Requisitos:** Python 3.8 o superior (no requiere bibliotecas externas).
* **Ejecucion:**
  1. Abre una terminal en la carpeta del repositorio.
  2. Ejecuta: 'pyton inventario_final.py'
  3. Ingresa los datos solicitados (Ejemplo:*Camisa Polo*,talla *M*, cantidad *10*).
  4. Escribe 'no' al finalizar para ver el reporte global del inventario.
