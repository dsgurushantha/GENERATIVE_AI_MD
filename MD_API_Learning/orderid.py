from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from bson import ObjectId
from pydantic import BaseModel

app=FastAPI(
    title="Order Details API",
    description="Order Details Database",
    version="1.0"
    )

#Db connection
client=MongoClient("mongodb://localhost:27017")
db=client["order_db"]
collection=db["orderguru"]

# Define pydantic structure

class Order(BaseModel):
    name:str
    age:int
    product:str
    email:str
    
@app.post("/orders")
def create_order(order:Order):
    # .model_dump() is used to update or create the pydantic model data into dictionary for MOngodb
    result=collection.insert_one(order.model_dump())
    
    return{
        "message":"Order is created",
        "_id":str(result.inserted_id)
    }
    

@app.get("/orders/get")
def get_order():
    orders=[]
    for order in collection.find():
        order["_id"]=str(order["_id"])
        orders.append(order)
    return orders

@app.get("/orders/get/{order_id}")
def get_single_order(order_id):
    result=collection.find_one(
        {"_id":ObjectId(order_id)}
    )
    
    if result is None:
        raise HTTPException(status_code=404, detail="order_id is not found")
    
    result["_id"]=str(result["_id"])
    return result

@app.put("/orders/{order_id}")
def update_order(order_id:str, order:dict):
    result=collection.update_one(
        {"_id":ObjectId(order_id)},
        {"$set":order}
    )
    
    return{
        "message":"order is updated"
    }
    
@app.delete("/orders/{order_id}")
def delete_order(order_id:str):
    result = collection.delete_one(
        {"_id":ObjectId(order_id)}
    )
    
    return{
        "message":"OrderID is deleted"
    }