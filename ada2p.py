def sistema_seguros():
    servicios = {}  # Diccionario para guardar las colas {1: [cola], 2: [cola]}
    contadores = {} # Para llevar el número de ticket correlativo por servicio

    print("--- SISTEMA DE ATENCIÓN DE SEGUROS ---")
    print("Comandos: C1 (Llegada servicio 1), A1 (Atender servicio 1), S (Salir)")

    while True:
        entrada = input("\nIngrese comando: ").upper()
        
        if entrada == 'S':
            break
            
        try:
            accion = entrada[0]          # 'C' o 'A'
            n_servicio = int(entrada[1:]) # El número del servicio

            # Si el servicio no existe en el sistema, lo creamos
            if n_servicio not in servicios:
                servicios[n_servicio] = []
                contadores[n_servicio] = 1

            if accion == 'C':
                # REGISTRAR CLIENTE
                ticket = contadores[n_servicio]
                servicios[n_servicio].append(ticket) # Encolar al final
                print(f"[SERVICIO {n_servicio}] Ticket entregado: {ticket}")
                contadores[n_servicio] += 1

            elif accion == 'A':
                # ATENDER CLIENTE
                if len(servicios[n_servicio]) > 0:
                    atendido = servicios[n_servicio].pop(0) # Desencolar el primero
                    print(f"[SERVICIO {n_servicio}] Llamando al ticket: {atendido}")
                else:
                    print(f"[!] No hay clientes en la cola del servicio {n_servicio}")
            else:
                print("Acción no válida. Use C o A.")

        except:
            print("Error: Formato inválido. Ejemplo: C1 o A1.")

if __name__ == "__main__":
    sistema_seguros()