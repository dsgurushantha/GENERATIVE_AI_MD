from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from bson import ObjectId

# FastAPI initialization
app = FastAPI(
    title="MD API Learning",
    description="Simple CRUD Operations",
    version="1.0"
)

# Connect the MongoDB 
client=MongoClient("mongodb://localhost:27017")
# In mongodb
# table -> collection
# Records/rows -> file

# Database Name
db=client["gurutest_db"]

# Database tablename : in Mongodb table is called as collection
collection=db["testg1"]

#CRUD Operations

#Create operations -> POST
@app.post("/students") # Decorator
def create_student(student:dict):
    result=collection.insert_one(student)
    
    return{
        "message":"student data has been created",
        "_id":str(result.inserted_id)
    }

#Read operations -> GET
#Get all
@app.get("/students/get")
def get_students():
    students=[]
    for student in collection.find():
        student["_id"]=str(student["_id"])
        students.append(student)
    
    return students 

# Get single details
@app.get("/students/get/{student_id}")
def get_single_student(student_id:str):
    result=collection.find_one(
        {"_id":ObjectId(student_id)}
    )
    if result is None:
        raise HTTPException(status_code=404, detail="Student not found")

    result["_id"] =str(result["_id"])
    return result

# Update the Record-> PUT
@app.put("/students/{student_id}") 
def update_student(student_id:str, student:dict):
    result=collection.update_one(
        {"_id":ObjectId(student_id)},
        {"$set":student}
    ) 
    return{
        "message":"Student data updated"
    }  

# Delete the Record -> DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id:str):
    result=collection.delete_one(
        {"_id":ObjectId(student_id)}
    )
    
    return{
        "message":"Student data is deleted"
    }
    
# Run the application using
# uvicorn main:app --reload
#  uvicorn <filename>:app --reload
