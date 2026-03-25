from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import sqlite3

load_dotenv()

llm = ChatOpenAI()

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {"messages": [response]}


conn = sqlite3.connect(database='chatbot.db', check_same_thread=False)
# Checkpointer
checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)


def retrieve_all_titles():
    all_titles = set()
    all_threads = retrieve_all_threads()
    for thread_id in all_threads:
        all_titles.add(chatbot.get_state(config={'configurable': {'thread_id': thread_id}})[3]['thread_title'])
    
    d = {}
    
    for thread_id, title in zip(all_threads, all_titles):
        d[thread_id] = title
    
    return d

# all_threads = retrieve_all_threads()


# for checkpoint in checkpointer.list(None):
#     print(checkpoint.config['configurable']['thread_id'])

# print(chatbot.get_state(config={'configurable': {'thread_id': '37cfcb36-7503-4eb5-a95b-09ce8b4616a2'}})[3]['thread_title'])
# print(retrieve_all_titles())