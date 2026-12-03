
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
    
@app.get("/search")
def search(q:str,limit:int=10):
    return {"query":q,"limit":limit}   
    
class Item(BaseModel):
    name:str
    price:float
@app.get("/items")
def create_item(item:Item):
    return {"added":item.name}       
    
    
    


