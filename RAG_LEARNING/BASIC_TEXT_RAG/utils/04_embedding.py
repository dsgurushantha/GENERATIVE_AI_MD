# import os
# from dotenv import load_dotenv
# from google import genai
# from google.genai import types
# import requests

# load_dotenv()

# GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
# GEMINI_CHAT_MODEL=os.getenv("GEMINI_CHAT_MODEL")
# GEMINI_EMBEDDING_MODEL=os.getenv("GEMINI_EMBEDDING_MODEL")

# client = genai.Client(api_key=GEMINI_API_KEY)

# def generate_embeddings(chunks, model):
#     vectors = []
    
#     for chunk in chunks:
#         response = client.models.embed_content(
#             model=GEMINI_EMBEDDING_MODEL,
#             contents=chunk
#         )

import os
import requests

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_URL = f"{OLLAMA_BASE_URL}/api/embeddings"

def generate_embeddings(chunks, model):
    # array or list
    vectors = []
    
    # 03_chunking.py will provide the chunks
    # asking to provide the embedding or vector
    for chunk in chunks:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model":model,
                "prompt":chunk
            }
        )
        
        # get the embeddings in json format
        data = response.json()
        
        # of embedding is not present then give the error
        if "embedding" not in data:
            print("Ollama response error:", data)
            raise Exception("embedding not retursned")
        
        # append all the embeddings into the vector array
        vectors.append(data["embedding"])
        
    return vectors