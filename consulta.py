import requests
import os
from dotenv import load_dotenv

load_dotenv()

SUA_CHAVE = str(os.getenv('API_KEY'))

valor = requests.get("https://v6.exchangerate-api.com/v6/" + SUA_CHAVE + "/latest/USD/")

print(valor.text)
print(os.getenv('API_KEY'))
      

      

