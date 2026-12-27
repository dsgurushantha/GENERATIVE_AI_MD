# Docker Commands

# IMAGES :

- List all Local images

  ```
         → docker images
  ```

- Delete an image

  ```
       → docker rmi &lt;image_name&gt;
  ```

- Remove unused images

  ```
        → docker image prune
  ```

- Build an image from a Dockerfile

  ```
        → docker build -t &lt;image_name&gt;: . //version is optional \
       → docker build -t &lt;image_name&gt;: . -no-cache //build without cache
  ```

# CONTAINER :

- List all Local containers (running & stopped) → docker ps -a
- List all running containers → docker ps
- Create & run a new container → docker run &lt;image name&gt; //if image not available locally, it’ll be downloaded from DockerHub
- Run container in background → docker run -d &lt;image name&gt;
- Run container with custom name → docker run - -name &lt;container_name&gt; &lt;image_name&gt;
- Port Binding in container → docker run -p&lt;host_port&gt;:&lt;container_port&gt; &lt;image_name&gt;
- Set environment variables in a container → docker run -e &lt;var_name&gt;=&lt;var_value&gt; &lt;container_name&gt; (or &lt;container_id&gt;)
- Start or Stop an existing container → docker start|stop &lt;container_name&gt; (or &lt;container_id&gt;)
- Inspect a running container → docker inspect &lt;container_name&gt; (or &lt;container_id&gt;)
- Delete a container docker rm &lt;container_name&gt; (or &lt;container_id&gt;)

# TROUBLESHOOT :

- Fetch logs of a container

  ```
      → docker logs &lt;container_name&gt; (or &lt;container_id&gt;)
  ```

- Open shell inside running container

  ```
     → docker exec -it &lt;container_name&gt;or &lt;container_id&gt;  /bin/bash
  
        Check the dependencies, env
  
      → docker exec -it &lt;container_name&gt;or &lt;container_id&gt; /bin/sh
  ```

# DOCKER HUB :

- Pull an image from DockerHub

  ```
           → docker pull &lt;image name&gt;
  ```

- Publish an image to DockerHub → docker push &lt;user name&gt;/&lt;image name&gt;

- Login into DockerHub → docker login -u &lt;image name&gt; Or docker login //also, docker logout to remove credentials

- Search for an image on DockerHub → docker search &lt;image name&gt;

# VOLUMES :

- List all Volumes → docker volume ls

- Create new Named volume → docker volume create &lt;volume_name&gt;

- Delete a Named volume → docker volume rm &lt;volume_name&gt;

- Mount Named volume with running container → docker run - -volume &lt;volume_name&gt;:&lt;mount_path&gt; //or using - -mount

  ```
      → docker run - -mount type=volume,src=&lt;volume_name&gt;,dest=&lt;mount_path&gt; 
  ```

- Mount Anonymous volume with running container → docker run - -volume &lt;mount_path&gt;

- To create a Bind Mount → docker run - -volume &lt;host_path&gt;:&lt;container_path&gt;

  ```
       //or using - -mount 
  
     → docker run - -mount type=bind,src=&lt;host_path&gt;,dest=&lt;container_path&gt;
  ```

- Remove unused local volumes → docker volume prune //for anonymous volumes

# NETWORK :

- List all networks

  ```
    → docker network ls
  ```

- Create a network

  ```
   → docker network create &lt;network_name&gt;
  
  EX: docker network create mongo-network
  ```

- Remove a network

  ```
    → docker network rm &lt;network_name&gt;
  ```

- Remove all unused networks

  ```
    → docker network prune
  ```

## 