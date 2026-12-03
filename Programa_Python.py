# ==========================================================
# FASE 5 - EVALUACIÓN FINAL POA
# Problema 2: Promociones menú restaurante
# Estudiante: Jeniffer Jiménez Pertuz
# Codigo: 213022_60
# ==========================================================

# --------------------------
# DATOS DE ENTRADA: Matriz con el menú
# Formato: [Nombre, Categoría, Precio Base]
# --------------------------
menu = [
    ["Caldo de mero", "Cremas y Caldos", 23500],
    ["Camaron apanado", "Entradas", 52900],
    ["Cazuela de mariscos", "Cazuelas", 58500],
    ["Mero al ajillo", "Pescados", 44200],
    ["Refresco grande", "Bebidas", 6000],
    ["Arroz con camaron", "Arroces", 42700],
    ["Arroz blu", "Arroces", 51900],
    ["Arroz con camaron pq", "Arroces", 19500]
]

# --------------------------
# PARÁMETROS DE LA PROMOCIÓN
# --------------------------
CATEGORIA_DESCUENTO = "Arroces"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15  # 15%

# --------------------------
# FUNCIÓN: Calcular precio final
# --------------------------
def calcular_precio_final(precio_base, categoria):
    """
    Recibe el precio base y la categoría de un producto.
    Retorna el precio final y un indicador de descuento aplicado.
    """
    if categoria == CATEGORIA_DESCUENTO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
        return precio_final, True
    else:
        return precio_base, False

# --------------------------
# PROGRAMA PRINCIPAL
# --------------------------
def main():
    print("=" * 70)
    print("           MENÚ DEL RESTAURANTE SEAFOOD — PROMOCIONES")
    print("=" * 70)
    print(f" Categoría con descuento: {CATEGORIA_DESCUENTO}")
    print(f" Descuento del {int(PORCENTAJE_DESCUENTO * 100)}% en productos sobre ${UMBRAL_PRECIO:,}")
    print("=" * 70)
    print(f"{'Producto':<25} | {'Precio Base':>12} | {'Precio Final':>14} | {'Descuento':>8}")
    print("-" * 70)
    
    # Recorrer la matriz con estructura repetitiva
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        precio_final, aplico = calcular_precio_final(precio_base, categoria)
        
        etiqueta = f"{int(PORCENTAJE_DESCUENTO * 100)}%" if aplico else "N/A"
        print(f" {nombre:<24} | ${precio_base:>11,.0f} | ${precio_final:>13,.0f} | {etiqueta:>7}")
    
    print("=" * 70)
    print(" Proceso finalizado correctamente")

# Ejecutar el programa
if __name__ == "__main__":
    main()