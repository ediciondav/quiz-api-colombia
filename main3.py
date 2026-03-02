import requests

# Endpoint para las regiones
url = "https://api-colombia.com/api/v1/Region"

response = requests.get(url)
regions = response.json()

print("--- PUNTO 3: REGIONES GEOGRÁFICAS ---")

# Recorremos todas las regiones (son poquitas, así que no limitamos la lista)
for region in regions:
    print(f"Región: {region['name']}")
    print(f"Info: {region['description']}")
    print("-" * 50)