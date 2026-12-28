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
client = MongoClient("mongodb://host.docker.internal:27017/")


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

# Pull and start the mongo database without username and password
# docker run -d -p 27017:27017 --name mongo_default mongo

#Convert this Dockerfile to DockerImage
# Open the path where you have written the Dockerfile and execute the below command
# By below command Dockerfile to DockerImage and Docker Image is created :g1app:1.0
# docker build -t g1app:1.0 .
# docker images. -> we can check and confirm our new docker image is created or not
 
#Use the above Docker image and create the container and run the applicaiton using the port
#Convert Docker Image to Docker Container and run it in port 8000
# docker run -d --name g1app -p 8000:8000 g1app:1.0

#after testing stop the container
# docker stop g1app
# docker stop mongo_default


# Individully want to run the application 
# uvicorn app:app --reload          