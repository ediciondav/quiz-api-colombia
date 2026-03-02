import requests

# Endpoint para atracciones turísticas
url = "https://api-colombia.com/api/v1/TouristicAttraction"

response = requests.get(url)
attractions = response.json()

print(f"--- PUNTO 4: ATRACCIONES TURÍSTICAS ({len(attractions)} registradas) ---")

# Mostramos solo las primeras 10 para que la consola no explote
for place in attractions[:10]:
    print(f"Lugar: {place['name']}")
    print(f"Ciudad (ID): {place['cityId']}")
    # Usamos .get() por si acaso alguna descripción viene vacía (buena práctica de TI)
    descripcion = place.get('description', 'Sin descripción disponible')
    print(f"Info: {descripcion[:150]}...") 
    print("-" * 60)