# FROM OS() -> it is also a docker image bring it from docker hub
# WORKDIR  -> Folder creation 
# COPY . . ( source dest) -> all our files where our dockerfile exists copy all the files
# RUN pip install -r requirements.txt -> Install all libraries
# EXPOSE 8000 -> User traffic comes from this port
# CMD ["python", "app.py" ]-> Execute the application

#prebuilt python base image from python stored in Docker hub which contais os
FROM python:3.12-slim   

# Run time folder creation
WORKDIR /test

#Run time all the files are copies
COPY . .

#Run time install all dependencies
RUN pip install -r requirements.txt

# Open port for user traffic
EXPOSE 8000

#Run time how this application can be run using command
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]

