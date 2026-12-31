# Agent and decision making logic
from google import genai
from config import GEMINI_API_KEY
from tools import ( calculator, get_current_time, get_weather)
from memory import save_message, get_recent_messages

client=genai.Client(
    api_key=GEMINI_API_KEY
)

def ask_agent(user_id, user_message):

    previous_messages = get_recent_messages(user_id)

    conversation = ""
    for role, message in previous_messages:
        conversation += f"{role}: {message}\n"

    # /System prompt
    prompt = f"""
    You are a helpful personal assistant.

    Here is the recent conversation:
    {conversation}

    Current user message:
    {user_message}

    Answer the user naturally.
    Use the available tools when necessary.
    """


    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        # contents=user_message,
        # Here we are informing to the agent I have provided the tool to you
        # use it as and when required. 
        # who will decide need to use a tool or not? -> LLM decides,
        # based on the system prompt LLM will decide tools needs to be use or not
        config={
            "tools":[calculator, get_current_time, get_weather]
        }
    )
    response = chat.send_message(prompt)

    answer= response.text

    save_message(user_id, "user", user_message)
    save_message(user_id, "assistant", answer)

    return answer