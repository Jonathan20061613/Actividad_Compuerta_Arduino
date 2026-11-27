import time
import serial
import serial.tools.list_ports


VELOCIDAD = 9600




def seleccionar_puerto() -> str | None:
    """Lista los puertos seriales disponibles y permite elegir uno."""
    puertos = list(serial.tools.list_ports.comports())


    if not puertos:
        print("No se detectaron puertos seriales conectados.")
        return None


    print("\nPuertos seriales disponibles:")
    for idx, puerto in enumerate(puertos, start=1):
        print(f"  [{idx}] {puerto.device} - {puerto.description}")


    while True:
        seleccion = input("Selecciona el número del puerto (o escribe el puerto manual, ej. COM3): ").strip()


        if seleccion.isdigit():
            indice = int(seleccion) - 1
            if 0 <= indice < len(puertos):
                return puertos[indice].device
            print("Número fuera de rango.")
        elif seleccion:
            return seleccion
        else:
            print("Entrada vacía, intenta de nuevo.")




def main() -> None:
    puerto = seleccionar_puerto()
    if not puerto:
        return


    arduino = None


    try:
        print(f"\nConectando a {puerto} a {VELOCIDAD} baudios...")
        arduino = serial.Serial(puerto, VELOCIDAD, timeout=2)


        # Espera el reinicio automático del Arduino al abrir el puerto serial
        time.sleep(2)
        arduino.reset_input_buffer()


        print("\n==========================================")
        print("   CONTROL DE COMPUERTA - ETAPA 1")
        print("==========================================")
        print("  A = Abrir compuerta (90°)")
        print("  C = Cerrar compuerta (0°)")
        print("  Q = Salir")
        print("==========================================")


        while True:
            opcion = input("\nIngresa una tecla (A / C / Q): ").strip().lower()


            if opcion == "a":
                arduino.write(b"A")
                time.sleep(0.1)
                respuesta = arduino.readline().decode("utf-8", errors="ignore").strip()
                print("Orden enviada: ABRIR (A)")
                print(f"Respuesta Arduino: {respuesta or 'Sin respuesta'}")


            elif opcion == "c":
                arduino.write(b"C")
                time.sleep(0.1)
                respuesta = arduino.readline().decode("utf-8", errors="ignore").strip()
                print("Orden enviada: CERRAR (C)")
                print(f"Respuesta Arduino: {respuesta or 'Sin respuesta'}")


            elif opcion == "q":
                print("Cerrando programa...")
                break


            else:
                print("Opción no válida. Usa 'A' para abrir, 'C' para cerrar o 'Q' para salir.")


    except serial.SerialException as error:
        print(f"\nError de comunicación serial: {error}")
        print("Verifica que el puerto sea el correcto y que el Monitor Serie de Arduino esté cerrado.")


    except KeyboardInterrupt:
        print("\nEjecución interrumpida por el usuario.")


    finally:
        if arduino is not None and arduino.is_open:
            arduino.close()
            print("Conexión serial cerrada.")




if __name__ == "__main__":
    main()