# Now we will work on the FastAPI
# from package/library import funcions
from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from bson import ObjectId

# Initialization of FastAPI
app =FastAPI(
    title="Welcome to the world of Student API CRUD Operation",
    description="CRUD API using FastAPI and Mongo",
    version="1.0"
)

# Connect to your Docker MongoDB container
# 1. Connect to your local Docker MongoDB
client = MongoClient("mongodb://localhost:27017/")

# 2.Create our own database called "training_db"
db=client["training_db"]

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
    
# get a single student by id
@app.get("/students/get/{student_id}")
def get_student_by_id(student_id:str):
    # find_one returns one document (or None), find would return a cursor
    student=collections.find_one(
        {"_id":ObjectId(student_id)}
    )

    if student is None:
        raise HTTPException(status_code=404, detail="student not found")

    # convert the ObjectId to str so it can be returned as JSON
    student["_id"]=str(student["_id"])
    return student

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

#  to update the entries
@app.put("/students/{student_id}")
def update_student(student_id:str, student:dict):
    result=collections.update_one(
        {"_id":ObjectId(student_id)},
        {"$set":student}
    )
    
    if result.modified_count ==0:
        raise HTTPException(status_code=404, detail="student not found")
    
    return{
        "message":"student updated"
    }
@app.delete("/students/{student_id}")
def delete_student(student_id:str):
    result=collections.delete_one(
        {"_id":ObjectId(student_id)}
    )
    return{
        "message":"Student data is deleted"
    }

