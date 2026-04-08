import os
from azure.cosmos import CosmosClient

COSMOS_ENDPOINT = os.getenv("COSMOS_ENDPOINT")
COSMOS_KEY = os.getenv("COSMOS_KEY")
DATABASE_NAME = "cloudmart"

client = None
database = None
products_container = None
cart_container = None
orders_container = None


def init_db():
    global client, database, products_container, cart_container, orders_container
    
    if not COSMOS_ENDPOINT or not COSMOS_KEY:
        print("Cosmos DB not configured")
        return False
    
    try:
        client = CosmosClient(COSMOS_ENDPOINT, COSMOS_KEY)
        database = client.get_database_client(DATABASE_NAME)
        products_container = database.get_container_client("products")
        cart_container = database.get_container_client("cart")
        orders_container = database.get_container_client("orders")
        print("Connected to Cosmos DB")
        return True
    except Exception as e:
        print("Error:", e)
        return False
