import requests

class DataExtractor:
    def __init__(self):
        self.base_url = "https://fakestoreapi.com"

    def fetch_products(self):
        response = requests.get(f"{self.base_url}/products")
    
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erro ao acessar API: {response.status_code}")
            return None

    def fetch_users(self):
        response = requests.get(f"{self.base_url}/users")

        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erro ao acessar API: {response.status_code}")
            return None

    def fetch_carts(self):
        response = requests.get(f"{self.base_url}/carts")

        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erro ao acessar API: {response.status_code}")
            return None
            