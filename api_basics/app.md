* Pre-requisites
1. how to install docker
2. how to run the mongodb -> docker pull mongo:7
*     docker run -d -p 27017:27017 mongo:7
 3.  create a venv and get into it and run pip instsll -r requirements.txt
 4. how to run the application: uvicorn app:app --reload
*  

# To Run the fastAPI we need to run the below command  
  
uvicorn api_basics.app:app --reload  
uvicorn <foldername>.app:app --reload

after this you will get
uvicorn api_basics.app:app --reload
INFO:     Will watch for changes in these directories: ['/Users/I321724/GURU_API_LEARNING']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [24468] using StatReload
INFO:     Started server process [24470]
INFO:     Waiting for application startup.
INFO:     Application startup complete.

To see in the UI: http://127.0.0.1:8000/docs
open the chrome and give the above link  

![alt text](image.png)  

  

insert_one() -> this function is responsible to insert the data into db, provided by mongo db

find() -> this function is responsible to find the data from the db  


_id: is created by default from mangobd make every data is unique,  which acts like primary key
ex:InsertOneResult(ObjectId('6b2c8f69c2ea573c89dc7b0e'), acknowledged=True)

append -> it is helpful to create the values  

update_one () -> Inbuilt function to update the data present in the db. based on the matched condition ans set will do the update

delete_one : responsible to delete the data from db

  
To Run the commands so we can execute the app.py file using the FastAPI or uvicorn as below  
fastapi dev app.py
Swagger UI: Open http://127.0.0.1:8000/docs  
  
Change the URL. app = FastAPI(docs_url="/swagger")

Disable Swagger UI. app = FastAPI(docs_url=None)  
  
uvicorn main:app --reload

• main: The name of your Python file (main.py, without the .py).
   app: The name of the FastAPI() instance inside main.py.
• --reload: Automatically restarts the server whenever you save changes to your code (ideal for local development; omit this flag in production).

Once running, open http://127.0.0 in your browser to access Swagger UI.








  
