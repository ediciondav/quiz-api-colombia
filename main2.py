import requests

# Endpoint para todos los departamentos
url = "https://api-colombia.com/api/v1/Department"

response = requests.get(url)
departments = response.json()

print(f"--- PUNTO 2: DEPARTAMENTOS ({len(departments)} encontrados) ---")

# Recorremos la lista para mostrar los primeros 5 (para no saturar tu consola)
for dep in departments[:5]:
    print(f"Departamento: {dep['name']}")
    print(f"Descripción: {dep['description'][:100]}...") # Solo los primeros 100 caracteres
    print("-" * 30)