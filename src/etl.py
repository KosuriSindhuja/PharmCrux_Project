from fastapi import FastAPI
from etl import run_sync

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is running"}

@app.post("/sync")
def sync_data():
    run_sync()  # this should call your PostgreSQL to Elasticsearch logic
    return {"message": "Data synced successfully"}
