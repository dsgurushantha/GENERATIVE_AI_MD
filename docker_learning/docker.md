# Docker Learning

Docker makes applications easier to build, run and move anywhere by making the container.\
Whenever we built an application it works perfectly in my laptop, but suddenly stops working on someone's laptop. → Docker solves this problem.

Ex: Assume Docker is Lunchbox

We will not pack only food, we will pack everything needed to eat it.

Similarly Docker packs your application, required libraries and dependencies and configurations into something called container.\
Now it has everything it needs to run. \
If our application needs to be handle by thousands of users than we can create a multiple containers to handle and scale it accordingly

So Docker makes the complete bundle or pakage or contains which is having, app, libraries, dependencies and config irrespective of operating system.

Docker containers are portable, lightweight, fast and pre packaged with all dependencies

![](./docker.assets/image-2.png)Whether you run it on your computer, laptop or server or you

Docker: DevOps Tool -&gt; Helps for Deployment

1. DB Mongo
2. RAG Chat Bot
3. AI Agent

Docker is a tool which will help to Deploy our application or other application based on the image

Deployment: Application to whom I want to see for others, I will put the application in such a place that others can access it\
place :server, cloud\
Making the application access by everyone is called Deployment

Deployment steps: BUILD -&gt; Configure -&gt; Release -&gt; Run and expose -&gt; Verify

steps or lifecycle of docker

1. Dockerfile → Instructions will be written
2. Docker image → is an executable file → Static screenshot/snapshot → Class
3. Docker container → Object

using one image we can create multiple containers.

![](./docker.assets/image.png)\### Docker commands

docker pull hello-world:latest → docker pull &lt;image name&gt;:latest

to make docker image to docker container → docker run &lt;image name&gt;

docker run -it → interactive mode

exit : exit from the container

docker stop &lt;container_id&gt;or&lt;name&gt; → it will stop the contaier

Hypervisor layer will be created and across operating system

Application to develop we need these 2 things

1. Programming language : code
2. Dependencies → Library

Docker file creation → Blue print of Container → mimic how our application looks

1. We need to define on which type of operating system we have built this application OS → Operating System
2. Create the Folder → mkdir
3. copy the code and dependencies of all the files
4. Install all the dependencies
5. Port open : application place where we need to run the app
6. Run the application

Docker file → Docker image → Docker container

Docker file → Docker Image : user the command :docker build will convert docker file to docker image. → Application is im compressed format → it does not have life → Applicaiton is not running.

Docker image → Docker container : use the command : docker run → Now application got the life, and the application will come to executable format.

The company will provide their own docker images which are provided in "Docker hub"

Ex: Dockerfile

FROM OS()

WORKDIR

COPY .(source) .(destination) → all your code will come and sit

RUN pip install -r requirements.txt

EXPOSE 8000 (port exposing)

CMD\["python3" , "app.py\]

Ex created:

FROM python:3.12-slim → Prebuilt operating system → base image

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY [app.py](http://app.py) .

EXPOSE 8000

CMD \["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"\]

execute