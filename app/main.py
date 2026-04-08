from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import app.database as db
from app.models import HealthResponse

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
def startup():
    db.init_db()


@app.get("/")
def homepage():
    return FileResponse("static/index.html")

@app.get("/health", response_model=HealthResponse)
def health():
    return {
        "status": "healthy",
        "database": "connected" if db.client else "not connected"
    }
@app.get("/api/v1/products")
def get_products():
    try:
        items = list(db.products_container.query_items(
            query="SELECT * FROM c",
            enable_cross_partition_query=True
        ))
        return items
    except Exception as e:
        return {"error": str(e)}

# ✅ GET categories
@app.get("/api/v1/categories")
def get_categories():
    return ["Electronics", "Clothing"]

# ✅ GET cart (dummy)
@app.get("/api/v1/cart")
def get_cart():
    return {
        "items": [],
        "total": 0
    }

# ✅ GET orders (dummy)
@app.get("/api/v1/orders")
def get_orders():
    return [
        {"id": 1, "status": "shipped"},
        {"id": 2, "status": "processing"}
    ]
