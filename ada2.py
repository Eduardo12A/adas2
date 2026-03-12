def sumar_colas(cola_a, cola_b):
    cola_resultado = []
    
    # Mientras ambas colas tengan elementos
    while len(cola_a) > 0 and len(cola_b) > 0:
        # pop(0) extrae el primer elemento (comportamiento de Cola)
        num_a = cola_a.pop(0)
        num_b = cola_b.pop(0)
        
        suma = num_a + num_b
        cola_resultado.append(suma)
        
    return cola_resultado

# Prueba del programa
cola_a = [3, 4, 2, 8, 12]
cola_b = [6, 2, 9, 11, 3]

resultado = sumar_colas(cola_a, cola_b)

print("Cola Resultado:", resultado)
# Salida esperada: [9, 6, 11, 19, 15]