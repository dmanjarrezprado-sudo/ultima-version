"""Punto de entrada principal de LocalHelp."""
import api
import utils


def mostrar_menu():
    print("\n" + "=" * 48)
    print("          SISTEMA LOCALHELP")
    print("       Recursos de apoyo comunitario")
    print("=" * 48)
    print("1. Buscar recursos comunitarios")
    print("2. Registrar solicitud de ayuda")
    print("3. Calcular distancia entre dos puntos")
    print("4. Salir")
    print("=" * 48)


def _leer_coordenada(mensaje):
    try:
        return float(input(mensaje).strip())
    except ValueError:
        raise ValueError("Ingrese un valor numérico válido.") from None


def opcion_buscar():
    print("\n--- BÚSQUEDA DE RECURSOS ---")
    cp = input("Código postal (5 dígitos): ").strip()
    ciudad = input("Ciudad (opcional): ").strip()
    estado = input("Estado (opcional): ").strip()
    categoria = input("Categoría (Alimentación, Vivienda, Salud, Educación, Ayuda comunitaria, Empleo, Servicios): ").strip()
    try:
        print("\n" + api.buscar_recursos_por_cp(cp, categoria, ciudad, estado))
    except ValueError as error:
        print(f"\n[Error] {error}")


def opcion_registrar():
    print("\n--- REGISTRO DE SOLICITUD ---")
    alias = input("Alias o identificador (no uses datos sensibles): ").strip()
    necesidad = input("Describe brevemente la ayuda que necesitas: ").strip()
    try:
        print("\n" + api.registrar_solicitud(alias, necesidad))
    except ValueError as error:
        print(f"\n[Error] {error}")


def opcion_distancia():
    print("\n--- DISTANCIA ENTRE DOS PUNTOS ---")
    try:
        lat1 = _leer_coordenada("Latitud del primer punto: ")
        lon1 = _leer_coordenada("Longitud del primer punto: ")
        lat2 = _leer_coordenada("Latitud del segundo punto: ")
        lon2 = _leer_coordenada("Longitud del segundo punto: ")
        distancia = utils.calcular_distancia_haversine(lat1, lon1, lat2, lon2)
        print(f"\nDistancia aproximada: {distancia:.2f} km")
    except ValueError as error:
        print(f"\n[Error] {error}")


def ejecutar_sistema():
    print("\nBienvenido a LocalHelp.")
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-4): ").strip()
        if opcion == "1":
            opcion_buscar()
        elif opcion == "2":
            opcion_registrar()
        elif opcion == "3":
            opcion_distancia()
        elif opcion == "4":
            print("\nGracias por utilizar LocalHelp. ¡Hasta pronto!")
            break
        else:
            print("\n[Alerta] Opción no válida. Seleccione del 1 al 4.")


if __name__ == "__main__":
    try:
        ejecutar_sistema()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPrograma cerrado por el usuario.")
