import streamlit as st
from langgraph_database_backened import chatbot, retrieve_all_threads, retrieve_all_titles
from title_conv import chat_title
from langchain_core.messages import HumanMessage
import uuid

chatbot_titles = {
    "friendly_conversational": [
        "What's on your mind today?",
        "How can I help you right now?",
        "What would you like to talk about?",
        "Got something to ask me?",
        "Tell me what's going on.",
        "What are you curious about today?",
        "How's your day going so far?",
        "What's the first thing you want to discuss?"
    ],

    "curious_thoughtful": [
        "What problem are you thinking through?",
        "What idea do you want to explore?",
        "What topic are you interested in today?",
        "What's been bothering you lately?",
        "What question is stuck in your head?",
        "What's the next goal you're working on?"
    ],

    "task_productivity": [
        "What do you want to work on today?",
        "What's your main priority right now?",
        "What do you need help figuring out?",
        "What's the next step in your project?"
    ],

    "casual_relaxed": [
        "Just thinking out loud? Type it here.",
        "Share whatever's on your mind — I'm listening."
    ]
}

import random

# # choose a random category
# category = random.choice(list(chatbot_titles.keys()))

# # choose a random title from that category
# placeholder = random.choice(chatbot_titles[category])




# ******************************************* utility functions *******************************************

def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state['message_history'] = []
    
def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)
        
        if thread_id not in st.session_state['thread_titles']:
            st.session_state['thread_titles'][thread_id] = "Untitled"

        
def load_conversation(thread_id):
    state = chatbot.get_state(config={'configurable': {'thread_id': thread_id}})
    # Check if messages key exists in state values, return empty list if not
    return state.values.get('messages', [])

# def create_title(user_input,thread_id):
#     if thread_id not in st.session_state['user_name']:
#         user_chatbot = chatbot.copy()
#         response = user_chatbot.invoke({'messages': [HumanMessage(content=f"write title for this conversation:  {user_input}")]})
#         st.session_state['thread_id'] = thread_id
#         st.session_state['user_name'] = response.get('messages')[0].content

def create_title(user_input, thread_id):
    """
    Create/update a nicer title for a thread only if current title is empty or 'Untitled'.
    """
    current_title = st.session_state['thread_titles'].get(thread_id, "")
    if current_title and current_title.lower() != "untitled":
        # already set to something meaningful; don't overwrite
        return
    CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}
    try:
        user_chatbot = chatbot.copy()
        response = user_chatbot.invoke({'messages': [HumanMessage(content=f"Write a short, 3 word title for this conversation: {user_input}")]},
                                       config=CONFIG)
    except Exception as e:
        # if invoke fails, fall back to a substring of the user input
        print(f"Error creating title for thread {thread_id}: {e}")
        st.session_state['thread_titles'][thread_id] = user_input.strip()[:40] or "Chat"
        return

    # robustly extract text from response (handles a few possible shapes)
    title = None
    try:
        # common shape: response.get('messages')[0].content
        msgs = response.get('messages') if hasattr(response, 'get') else None
        if msgs:
            title = msgs[-1].content
    except Exception:
        title = None

    # set the title (trim whitespace)
    st.session_state['thread_titles'][thread_id] = title.strip()



#  ******************************************* Session Setup  *******************************************
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []
    
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()
    
    
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retrieve_all_threads()
    
if 'user_name' not in st.session_state:
    st.session_state['user_name'] = ''
    
# mapping from thread_id -> title shown in sidebar buttons
if 'thread_titles' not in st.session_state:
    st.session_state['thread_titles'] = retrieve_all_titles()
    
    
add_thread(st.session_state['thread_id'])
if st.session_state['thread_id'] not in st.session_state['thread_titles']:
    st.session_state['thread_titles'][st.session_state['thread_id']] = "Current Chat"
    
if "chat_title" not in st.session_state:
    category = random.choice(list(chatbot_titles.keys()))
    st.session_state["chat_title"] = random.choice(chatbot_titles[category])

# Display fixed title for this chat
st.markdown(f"### 💬 {st.session_state['chat_title']}")





# ******************************************* Sidebar UI *******************************************
st.sidebar.title("LangGraph ChatBot")

if st.sidebar.button("New Chat",key="new_chat_bn"):
    reset_chat()

st.sidebar.header('My Conversation History')

# iterate threads in reverse (most recent first)
for thread_id in reversed(st.session_state['chat_threads']):
    # get a readable label for the button
    label = st.session_state['thread_titles'].get(thread_id, str(thread_id))
    # IMPORTANT: provide a unique key for each button (use thread_id)
    btn_key = f"thread_btn_{thread_id}"
    if st.sidebar.button(label=label, key=btn_key):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)

        temp_messages = []
        for message in messages:
            if isinstance(message, HumanMessage):
                role = "user"
            else:
                role = "assistant"
            temp_messages.append({'role': role, 'content': message.content})

        st.session_state['message_history'] = temp_messages



# ******************************************* Main UI *******************************************

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])


user_input = st.chat_input('Type here')



if user_input:
    
    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)
    
    create_title(user_input, st.session_state['thread_id'])
    
    CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}, "thread_title": st.session_state['thread_titles'][st.session_state['thread_id']]}
    
    

    # first add the message to message_history
    with st.chat_message('assistant'):

        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config= CONFIG,
                stream_mode= 'messages'
            )
        )
        # ai_message.get()

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    
    
