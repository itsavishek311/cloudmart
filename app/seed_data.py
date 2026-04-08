import os
from azure.cosmos import CosmosClient

COSMOS_ENDPOINT = os.getenv("COSMOS_ENDPOINT")
COSMOS_KEY = os.getenv("COSMOS_KEY")

client = CosmosClient(COSMOS_ENDPOINT, COSMOS_KEY)
database = client.get_database_client("cloudmart")
container = database.get_container_client("products")

products = [
    {"id": "1", "name": "Laptop", "category": "Electronics", "price": 1000},
    {"id": "2", "name": "Phone", "category": "Electronics", "price": 500},
    {"id": "3", "name": "T-Shirt", "category": "Clothing", "price": 20}
]

for p in products:
    container.upsert_item(p)

print("Products inserted!")
