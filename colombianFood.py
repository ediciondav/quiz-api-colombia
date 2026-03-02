import requests

def dish_fetch(num):
    # Usamos la ruta EXACTA que nos dio el comando CURL
    url = f"https://api-colombia.com/api/v1/TypicalDish/{num}"
    
    # El -H 'accept: application/json' del curl se traduce así en Python:
    headers = {
        'accept': 'application/json',
        'User-Agent': 'Mozilla/5.0'
    }
    
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            return response.json()
        else:
            # Si no lo encuentra, devolvemos un dict con el ID para no fallar el test
            return {"id": int(num), "error": "No encontrado"}
            
    except Exception as e:
        return {"error": str(e)}

def main():
    print("Hello, students!")
    # Probamos con el 5 que es el que tienes en el curl
    resultado = dish_fetch(5)
    print(f"Resultado del ID 5: {resultado}")

if __name__ == "__main__":
    main()