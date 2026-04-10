from fastapi import FastAPI

app = FastAPI(title="Simple REST API", description="A basic FastAPI application")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Simple REST API"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

@app.post("/items/")
def create_item(item: dict):
    return {"item": item, "message": "Item created"}

# To run the server, use: uvicorn main:app --reload