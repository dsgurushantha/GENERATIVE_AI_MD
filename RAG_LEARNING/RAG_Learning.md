# GEN AI vs AI Agent vs Agentic AI

Gen AI → Generative AI

Gen AI is responsible to **generate** content to user.

Ex: text, image, video, information

AI Agent → Whenever **one Agent** is responsible to do a work. → for Particular task

Ex: Agent which summerize the document for user.\
In this user will not give any input to it, It automatically fetches the data from drive and summarize it an keep it ready for you

Ex: smart financial agent

Agentic AI → **Multiple agents** work together to accomplish a task or multiple tasks.

The communication is established here.

# RAG → Retrieval Augmented Generation

It is part of GEN AI.

I need to some input from huge database or excel but it is difficult me for to gothrough it completely and look it into it and answer for question for human it is little bit difficult, So user created the RAG system so it will go through it completely and it will fetch the answer from it only then it will give the proper answer and generate the right information from the Database or excel and generate the answer beautiful using the LLM→ Large Language Model

### Why RAG came into Picture?

RAG means ChatBot

1. How the documents are stored in the database.
2. how our chatbot will understand the questions from user and bring the data from the database and generate the answer properly

Three process for RAG

1. Ingestion → How will you store the document inside the database
2. Retrieval → When a user asks a question how the right answer is picked from the db
3. Generation → based on the Retrieved answers(context) how LLM generate the final answer for the user question

# How to do Ingestion. → Data is king

5 stages

1. **Data Fetch**

   Data is anywhere, we need to bring that remote data to our local system

   - It is responsible to get the data from remote place, may be data is present in the website, pdf or anywhere, extract the data from data source.

   - [loader.py](http://loader.py)

     Loader file is responsible to extract the data from the datasource.

     The pdf which is present in local, how would I extract the data from it

2. **Prepocessing** → Data cleaning : remove unnecessary data → Data analysis is to be done.

   - [preprocessing.py](http://preprocessing.py)

     In Preprocessing we will make ensure that all unwanted data should be removed from our datasource.

     Ex: page number, header, footer, title, blank space

3. **Chunking**

   If I give the whole data to the system, then it is very difficult to process it

   ex: We cannot eat the complete Pizza as a whole, So we will slice it into multiple pieces and eat.

   So we use the same logic for data also, we will split or divide or breadk down data into multiple chunks.

   Based on the good chunking technique we will breakdown the data.

   Chunking is the process of bresking down data into multiple small fragments which are called chunks

   - [chunking.py](http://chunking.py)

4. **Embedding** : Every chunks is converted into numerical value and this numerical value is called vectors or embeddings.

   Embedding Models: will convert chunks into numerical values(ML Engineers)

   The numerical value between each other is lesser than the relation ship between is closure and this will help for us in Retrieval part.

   How Embedding model give numeric value to words

   Earned leave → 1.2

   Sick leave → 1.4

   Bonus → 2.3

   WFH → 3.2

   <img src="./RAG_Learning.assets/image.png" width="640" />![](./RAG_Learning.assets/image-2.png)d1, d2, .. . . d100.→ are dimension

   0.6, 0.9….. → are given by embedding model

   We need embedding model

   ollama run nomic-embed-text:latest → install this in ollama

   Why we need to conver chunk into numerical value?

   - [embedding.py](http://embedding.py)

5. **Store in Vector Databse**

   to start a docker container of qdrant run the below command in powershell of windows

   docker run -d --name qdrant -p 6333:6333 -p 6334:6334 -v qdrant_storage:/qdrant/storage qdrant/qdrant

   Multiple specialized vector databases to store vector are there: qdrant, pinecone, faiss, chromadb

   to access locally\
   <http://localhost:6333/dashboard#/collections>

   - [vectorstore.py](http://vectorstore.py)

     whenever you are storing the data in db, you would store both vector as well as the subsequent chunk in the db and also metadata.

768 vector_size means : the data is represented in 768 dimension

# Retrieval

User will ask the question how manu sick leaves can I take?

user question is passed to Embedding moodel then we will get the Vectors/Embedding Value.

Top k parameter: here we will get the 3 chunks of top 3 matching.

Give me the 3 nearest vector to the given embedding value or vector from DB

these 3 vectors are called the context and the question of embedded value is given to LLM.

LLM will check the nearest answer from these 3 vectors and get the answer from these 3 chunks only based on the cosine similarity is used to find the nearest vector inside the vector db.

We need to use the same embedding model for Retrieval side also.

Based on the System prompt we will ask LLM to give the answer based on the prompt

Based on Embedded value it will fetch the nearest embedded value and context and generate the answer. It will figure out the similarity it will fetch, the factor is : embedded value

# Advanced RAG concepts

## Hybrid Search and Re-ranking

**Hybrid Search**:→ used at the user level

 Exact key word search, → AI match 

Semantic search→ ML, LLM, DL, ML

**Reranking** → The retreived chunks from the db is compared against the user query\
Rerank scrore → cross encoder(re-ranker) → will give the rank to the chunks which is nearest to the question

Chunk 2 → 1

Chunk3 → 4

chunk 3 → 2

**Query rewrite**: User question is sent to small LLM and it will reframe in better way and pass to embedding model