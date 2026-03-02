import requests
import requests

# Definimos la URL del endpoint
url = "https://api-colombia.com/api/v1/Country/Colombia"

# Hacemos la petición GET
response = requests.get(url)

# Convertimos la respuesta a JSON (diccionario de Python)
data = response.json()

print("--- PUNTO 1: GENERAL (PYTHON) ---")
print(f"Nombre: {data['name']}")
print(f"Descripción: {data['description']}")
print(f"Moneda: {data['currencyCode']}")