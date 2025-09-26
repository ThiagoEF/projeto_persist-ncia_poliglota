from pymongo import MongoClient
from bson import json_util
import json

# URI do MongoDB - altere se necessário (ex: para Atlas)
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "persistencia_poliglota"
COLLECTION_NAME = "locais"

def get_client():
    """Retorna cliente MongoDB."""
    return MongoClient(MONGO_URI)

def init_mongo():
    """Inicializa a conexão com MongoDB e cria a coleção se não existir."""
    client = get_client()
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    
    # Remove documentos existentes
    collection.delete_many({})
    
    # Insere dados de exemplo
    exemplo1 = {
        "nome_local": "Praça da Independência",
        "cidade": "João Pessoa",
        "coordenadas": {"latitude": -7.11532, "longitude": -34.861},
        "descricao": "Ponto turístico central da cidade."
    }
    exemplo2 = {
        "nome_local": "Praia de Tambaú",
        "cidade": "João Pessoa",
        "coordenadas": {"latitude": -7.145, "longitude": -34.915},
        "descricao": "Praia urbana popular."
    }
    exemplo3 = {
        "nome_local": "Marco Zero",
        "cidade": "Recife",
        "coordenadas": {"latitude": -8.057, "longitude": -34.881},
        "descricao": "Ponto histórico no centro."
    }
    exemplo4 = {
        "nome_local": "Praia de Boa Viagem",
        "cidade": "Recife",
        "coordenadas": {"latitude": -8.126, "longitude": -34.902},
        "descricao": "Famosa praia urbana com piscinas naturais."
    }
    exemplo5 = {
        "nome_local": "Fortaleza de São João",
        "cidade": "Natal",
        "coordenadas": {"latitude": -5.789, "longitude": -35.191},
        "descricao": "Fortaleza histórica com vista para o mar."
    }
    
    collection.insert_many([exemplo1, exemplo2, exemplo3, exemplo4, exemplo5])
    client.close()
    return "Coleção MongoDB inicializada com exemplos!"

def inserir_local(nome_local, cidade, latitude, longitude, descricao):
    """Insere um novo local no MongoDB."""
    client = get_client()
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    documento = {
        "nome_local": nome_local,
        "cidade": cidade,
        "coordenadas": {"latitude": latitude, "longitude": longitude},
        "descricao": descricao
    }
    resultado = collection.insert_one(documento)
    client.close()
    return f"Local inserido com ID: {resultado.inserted_id}"

def listar_locais_por_cidade(cidade):
    """Lista locais do MongoDB por cidade."""
    client = get_client()
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    locais = list(collection.find({"cidade": cidade}))
    client.close()
    # Converte para JSON legível
    return json.loads(json_util.dumps(locais))

def listar_todos_locais():
    """Lista todos os locais do MongoDB."""
    client = get_client()
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    locais = list(collection.find())
    client.close()
    return json.loads(json_util.dumps(locais))

# Inicializa com exemplos
init_mongo()