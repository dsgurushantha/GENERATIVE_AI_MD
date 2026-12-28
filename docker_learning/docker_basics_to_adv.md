# Docker Learning

Docker is a DevOps tool

Docker is a Opensource tool

Advanrages: portable, lightweight, less consumption of CPU and memory, cost effective, free use.

to avoid version incompatibility, Intersharable across DEV-TEST-PROD

Why Docker came?

Ex If we are created an application in machine A(App +dependencies) which is running smoothly, now we will do a bundle of(app + dependencies) and will share with machine B and try to run the application without installing the dependecies individually irrespective of the operating system in Machine B.

So Docker is a standardized way to share our application with its dependencies, replicating entire local environment of our application across large team.

properties : Portable and lightweight.

Docker image is an executable file which is having instructions to build docker container.

Docker image is a blue print and docker container is an object ( class - object).

Docker container is a running instance where as Docker image is a static snapshot.

Ex: our operating system is mac os, but I need to create an application using ubuntu but how this is possible because I have Macbook, but using Docker we can achieve this using completely isolation osuing Docker container. (docker run -it ubuntu, root node is created)

Deploymenr means people can access our applicatrion from once place : cloud or server

3 steps for deploying the application: Docker lifecycle

1. Docker file
2. Docker image
3. Docker container

To Develop any application we need these 2 components

1. Code : Programming Language
2. Libraries : Dependecies

# Docker Commands

To check the Docker is installed in our laptop or not

**docker**

To check the Docker version in our laptop

**docker -v**

Collection of Docker image: Docker Hub: [hub.docker.com](http://hub.docker.com)

Delete container first and then delete image

Tag is a version or variant of the docker image

By default the latest image is pulled

**PULL**

**docker pull &lt;image_name&gt;**

Ex: docker pull mysql

**LIST of IMAGES**

**docker images**

**Run the image so Container is created**

**docker run &lt;image_name&gt;**

Ex: docker run ubuntu

it → interactive mode. → control will move inside the container

**docker run -it &lt;image_name&gt;**

Ex:docker run -it ubuntu

**To stop the conatiner or come out of the container**

**exit** → it will stop the container

**To check which all containers are there in our system**

**docker ps -a**

**To check the Running container**

**docker ps**

**To stop the container**

**docker stop &lt;container_name&gt; or &lt;container_id&gt;**

**To Start the container → run the existing container**

**docker start &lt;container_name&gt; or &lt;container_id&gt;**

**Remove or Destory or Delete an image**

**docker rmi &lt;image_name&gt;**

**Remove container**

**docker rm &lt;container_name&gt;**

***To Delete the image first we need to delete the container first and then image.***

**Docker Version**

If we want to pull the particular vestion then we need to mention the version.

**docker pull &lt;image_name&gt;:version**

**tags are nothing but version or variant of the image**

Ex: docker pull mysql:8.0

**-d → dettached mode**: we can run the container in the background

Ex: docker run -d mysql

bydefault → attached mode

**-e → environment variables**

Ex: docker run -d -e MYSQL_ROOT_PASSWORD=secret mysql

**- - name → custom name**

Ex: docker run -d -e MYSQL_ROOT_PASSWORD=secret --name mysql-older mysql:8.0

**Docker Image Layer**

Docker image is having separate layers.

Container → Layer2 → Layer 1 → Base layer

When we create a new container, a new writable layer(called container layer) is added on top of all underlying layers.

Except Container layer all other layers are read only i.e immutable, we cannot change.

When we use the same image with differnt version then the existing version is having some layers already installed, so while doenloading the another version of the same image it says some of the layers are present then these layers are mentioned as "already exists" and others are downloaded.

### Port Binding (-p)

port should be binded to container, these ports are different from the host machine.

**docker run -p8080:3306 IMAGE_NAME**

Ex: 3306 is the container port

**-p&lt;hostport&gt;:&lt;container port&gt;**

Port Binding is the mechanism of binding host port is mapped with container port is called Port Binding.

ex:-p8080:3306 for mysql

once we have the docker images with us then when we are creating the container then we will use the port binding.

docker images

Ex: docker run -d -e MYSQL_ROOT_PASSWORD=secret - - name mysql-latest -p8080:3306 mysql

when we are binding the same image with different version then we need to bind the different images with different port of the host so we can create the container separately and running in different ports.

Docker was built for Linux based kernel

Docker Hub: provides a hypervisor layer which internally uses light weight linux distribution based vm it.

# Troubleshoot commands

Logs

**docker logs &lt;container_id&gt;**

docker exec → allow us inside the container running already, check files and dependencies and env vairiables

**docker exec -it &lt;container_id&gt; /bin/bash**

**docker exec -it &lt;container_id&gt; /bin/sh**

### **Docker Networks**

**docker network ls**

**docker network create &lt;network_name&gt;**

# Developing with Docker

Steps:

1. create an python application for API call , POST and GET

2. Ex for Mongo and Mongo express image

   username: admin

   password:qwerty

   mongoexpress : username:admin, password: pass

3. docker pull mongo → but we need to add the ports also

   docker run -d -p27017:27017 --name mongo --network mongo-network -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=qwerty mongo

4. mongo express

   docker run -d -p8081:8081 --name mongo-express --network mongo-network -e ME_CONFIG_MONGODB_ADMINUSERNAME=admin -e ME_CONFIG_MONGODB_ADMINPASSWORD=qwerty -e ME_CONFIG_MONGODB_URL="mongodb://admin:qwerty@mongo:27017" mongo-express

5. Run localhost:8081 (admin, pass) are credentials for mongo-express

6. Run the python application: uvicorn prg:app --reload

7. <http://localhost:8000/students/get>

8. <http://127.0.0.1:8000/docs#/default/get_students_students_get_get>

UI login

<http://localhost:8081/>

username:admin

password:pass

![](./docker_basics_to_adv.assets/image.png)# Docker Compose

Docker compose is a tool for defining and running multi container applications

It will make us easy writing the commands in file instead of terminal for developer

We will write a file instead of running command in terminal called .YAML file

YAML → YET ANOTHER MARKUP LANGUAGE

Commands are written in the .yaml file and execute this file, Because if we edit the command in the terminal is liitle difficult but in file we can edit easily and run this file using Docker Compose.

Real life example we use multiple container

compose.yaml is a file name.

version option is obsolete

We need to define container name as services

in YAML file indentation is very imp using tab.

YAML file is having list of instructions to run this we use Docker compass

**Docker compose is having 2 commnds**

To run this YAML we need to go inside the folder where this YAML file is present.

Now the default network is created by docker compose command and these containers are run inside the default network

**docker compose -f &lt;fileName.yaml&gt; up -d**

up : create and start the containers

**docler compose -f &lt;fileName.yaml&gt; down**

down: delete or remove permanently

before running docker compose we need to run the docker network commands

1. In YAML file there is no network command → but there is a default network will be created and all the containers are run in that container → docker compose will create a default network will be created automatically and containers will be running in that default network
2. delete the previous containers, because we need to free up the ports

**Command: docker compose -f compose.yaml up -d**

![](./docker_basics_to_adv.assets/image-2.png)![](./docker_basics_to_adv.assets/image-3.png)**Deleting container command : docker compose -f compose.yaml down**

![](./docker_basics_to_adv.assets/image-4.png)# Dockerizing our Application→Dockerfile Creation

Dockerizing our APP:

college_app → Docker image → Docker container. : process is called dockerizing the app and deploy

Jenkins or GIthub Actions will do application to converting into dockerization.

Dockerization can be done using Dockerfile

Dockerfile: Blueprint which says how docker image and docker containers can be build, and it is having the instructions how to do dockerize.

Template for Dockerfile instructions

- FROM → base image → OS→ node or python:3.12
- WORKDIR → Folder → path where files are copied and executing the commands
- COPY → → copy code and dependencies → host → image
- ENV → Environment
- RUN → → Install all dependencies Instructions to execute the command →we can have multiple RUN
- EXPOSE → Open the Port
- CMD → but only one CMD

&lt;Dockerfile Template&gt; → Trying to mimic our applicaiton how it is running locally

1. OS
2. Folder
3. Copying the code and dependencies
4. Install all the dependecies
5. Port Open :Trafiic open for application
6. Run the application

Example

- FROM python:3.12

- WORKDIR /usr/local/app

  - Install the application dependencies

- COPY requirements.txt ./

- RUN pip install --no-cache-dir -r requirements.txt

  - Copy in the source code

- COPY src ./src

- EXPOSE 5000

  - Set up an app user so the container

- RUN useradd app

- USER app

- CMD \[ "uvicorn", "app.main:app", "—host", "0.0.0.0", " —port ". "8080"\]

  (uvicorn college:app --reload)

- EXPOSE

- ENV

After executing this file our applicaiton will convert into docker image and then docker container

Data persistance : docker volumes

**To create an docker image from the dockerfile we need to run the below command**

**Command : docker build -t testapp:1.0 .**

Docker image is an complete application in compressed format or static snapshot which cannot be run independently → it has no life.

**Convert this Docker image to Docker container → Docker run**

**Docker container is having the life and the application will run in docker container**

Docker hub: where all the docker images are available.→ all companies will create the docker image and push it similar to Github here it is Docker Hub

Ex of Docker file creation

FROM 

# Docker Volumesv→ used for memory

volumes are persistent data stores for containers.

By default in container once restarted the data will be lost.

Extra space which is managed by docker or host system.

the space which stores the data once the container is restarted the data is loaded from this space.

Multiple containers are also mapped to single volume space.

volume is mapped to some directory

ex: /desktop/data

host_path:cont_path(mount)

docker run -it -v &lt;absolutepath&gt;:&lt;containerpath&gt; ubuntu

ex: docker run -it -v /Users/I321724/docker_data:/test/data ubuntu

**docker volume ls**

**docker volume create &lt;VOL_NAME&gt;. → named volume/custom volume**

**By default these volumes are created in**

**windows: C:\\ProgramData\\docker\\volumes**

**Mac/Linux : /var/lib/docker/volumes**

**docker volume rm &lt;VOL_NAME&gt;**

For Running container how we can attach the volumes

**Name Volumes → docker manages**

**docker run -v &lt;vol_name&gt;:&lt;cont_dir&gt;**

**Anonymuos volumes. → docker manages**

**docker run -v &lt;mount_path&gt;**

**Bind mount → host manages**

**docker run -v &lt;host_dir&gt;:&lt;cont_dir&gt;**

**Flags**

**--volume**

**ex: docker run --volume &lt;volume-name&gt;:&lt;mount-path&gt;**

**--mount**

**Ex: docker run --mount type=volume, src=&lt;vol_name&gt;, dst=&lt;mount_path&gt;**

**unused volumes can be deleted**

**docker volume prune**

**Docker Network**

**different type of driver**

1. bridge(defult, custom)
2. null
3. host

By default the bridge type of driver is created, when the containers are created those are connected with bridge driver.

When multiple containers can interact in the same host then bridge driver is used.

Host driver: No IP address,

NULL : completely isolate a container frm host and other containers.