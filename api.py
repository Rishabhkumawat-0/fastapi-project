from fastapi import FastAPI, HTTPException
import json

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/data")
async def get_all_data():
    with open('data.json', 'r') as f:
        data = json.load(f)
    return data

@app.get("/data/search")
async def search_data(name: str = None, email: str = None):
   
    with open("data.json", "r") as f:
        data = json.load(f)

    results = []
    for item in data:
        if name and name.lower() in item["name"].lower():
            results.append(item)
        elif email and email.lower() in item["email"].lower():
            results.append(item)

    return results

    
@app.get("/data/{item_id}")
async def get_data_by_id(item_id: int):
    with open('data.json', 'r') as f:
            data = json.load(f)
    
    
    for item in data:
        if item["id"] == item_id:
            return item
    
    



