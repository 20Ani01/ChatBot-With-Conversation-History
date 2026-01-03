# Create your Own .env file for the keys required. The format of the file is given below -
'''
GROQ_API_KEY="" # Fill you Groq API Key here
'''

import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import HumanMessage
from langchain_core.runnables.history import RunnableWithMessageHistory

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

model = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=groq_api_key
)

store = {}


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

with_message_history = RunnableWithMessageHistory(model, get_session_history)

config = {
    "configurable": {
        "session_id": "chat_1"
    }
}

print("Chat started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Bye")
        break
    
    response = with_message_history.invoke(
        [HumanMessage(content=user_input)],
        config=config
    )

    print("Assistant:", response.content)





# Questions example - 
# Lets Run The Code - 

# My name is Anirban, and I’m learning AI
# Lets Ask from this info?
# What am I learning?
# Do you remember my name?

# Summarize our conversation so far.
