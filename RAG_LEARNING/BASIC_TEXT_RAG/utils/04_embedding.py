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