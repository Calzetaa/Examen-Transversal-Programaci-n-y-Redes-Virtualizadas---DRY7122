import requests

API_KEY = "4ad8de29-9e1c-4d1c-a894-0cf0f23f6776"
GEOCODE_URL = "https://graphhopper.com/api/1/geocode"
ROUTE_URL = "https://graphhopper.com/api/1/route"

medios_validos = {
    "1": "car",
    "2": "bike",
    "3": "foot",
}

def geocodificar(ciudad):
    params = {"q": ciudad, "locale": "es", "limit": 1, "key": API_KEY}
    r = requests.get(GEOCODE_URL, params=params)
    data = r.json()
    if data.get("hits"):
        punto = data["hits"][0]["point"]
        return punto["lat"], punto["lng"]
    return None

def main():
    while True:
        origen = input("Ciudad de Origen (Chile): ")
        if origen.lower() == "s":
            break
        destino = input("Ciudad de Destino (Argentina): ")
        if destino.lower() == "s":
            break

        print("Medio de transporte: 1) Auto  2) Bicicleta  3) A pie")
        opcion = input("Elige una opción: ")
        vehiculo = medios_validos.get(opcion, "car")

        p_origen = geocodificar(origen)
        p_destino = geocodificar(destino)

        if not p_origen or not p_destino:
            print("No se pudo geolocalizar una de las ciudades ingresadas.")
        else:
            params = {
                "point": [f"{p_origen[0]},{p_origen[1]}", f"{p_destino[0]},{p_destino[1]}"],
                "vehicle": vehiculo,
                "locale": "es",
                "instructions": "true",
                "points_encoded": "false",
                "key": API_KEY,
            }
            r = requests.get(ROUTE_URL, params=params)
            data = r.json()

            if "paths" in data:
                ruta = data["paths"][0]
                distancia_km = ruta["distance"] / 1000
                distancia_millas = distancia_km * 0.621371
                duracion_min = ruta["time"] / 60000

                print("=" * 50)
                print(f"Ruta de {origen} a {destino}  (modo: {vehiculo})")
                print(f"Distancia: {distancia_km:.2f} km / {distancia_millas:.2f} millas")
                print(f"Duración del viaje: {duracion_min:.1f} minutos")
                print("-" * 50)
                print("Narrativa del viaje:")
                for paso in ruta["instructions"]:
                    print(f"  - {paso['text']}")
                print("=" * 50)
            else:
                print("No se pudo calcular la ruta:", data.get("message", data))

        salida = input("\nPresiona 's' para salir o Enter para continuar: ")
        if salida.lower() == "s":
            break

if __name__ == "__main__":
    main()
