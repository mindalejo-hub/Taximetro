def calcular_total(distancia, precio_km=4000):
    """Calcula el total bruto y aplica descuento si aplica."""
    total_bruto = distancia * precio_km
    
    if distancia > 10:
        descuento = total_bruto * 0.10
        total_final = total_bruto - descuento
        aplicó_descuento = True
    else:
        total_final = total_bruto
        aplicó_descuento = False
        
    return total_final, aplicó_descuento

def mostrar_recibo(total, tuvo_descuento):
    """Imprime el resultado final de forma elegante."""
    if tuvo_descuento:
        print("Se aplicó un 10% de descuento por viaje largo.")
    else:
        print("Tarifa normal aplicada.")
    elif
    # Usamos :.0f para que no salgan decimales innecesarios
    print(f"Total a pagar: ${total:,.0f} pesos")

# --- Bloque Principal ---
distancia_usuario = float(input("Ingrese los kilómetros recorridos: "))

# Llamamos a las funciones
resultado, descuento_activado = calcular_total(distancia_usuario)
mostrar_recibo(resultado, descuento_activado) # IMPRIME EL RESULTADO FINAL