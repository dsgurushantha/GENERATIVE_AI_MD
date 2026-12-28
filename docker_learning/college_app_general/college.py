from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from bson import ObjectId

app=FastAPI(
    title="G M I T College",
    description="Student details",
    version="1.0"
)

# Connect to your Docker MongoDB container
# 1. Connect to your local Docker MongoDB
# docker run -d -p27017:27017 --name mongoguru mongo 
client = MongoClient("mongodb://localhost:27017/")


# 2.Create our own database called "training_db"
db=client["college_db"]

# 3.Create our own table/collections
collections=db["students"]  

# for students table the data is not inserted so in the collections it is not coming
@app.post("/students")
def create_student(student: dict):
    result=collections.insert_one(student)
    
    return{
        "message":"student data has been created",
        "_id":str(result.inserted_id)
    }

# get API call
@app.get("/students/get")
def get_students():
    students=[]
    for student in collections.find():
        # InsertOneResult(ObjectId('6b2c8f69c2ea573c89dc7b0e'), acknowledged=True)
        # convert the objectid to str
        student["_id"]=str(student["_id"])
        students.append(student)
    return students
# docker run -d -p 27017:27017 --name mongo_default mongo
# uvicorn college:app --reload          