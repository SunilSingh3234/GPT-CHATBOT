import os
import json

import streamlit as st
import openai

# config open ai api key
working_dir=os.path.dirname(os.path.abspath(__file__))
config_data=json.load(open(f"{working_dir}/config.json"))
OPENAI_API_KEY=config_data["OPENAI_API_KEY"]
openai.api_key=OPENAI_API_KEY

# config streamlit page setting

st.set_page_config(
    page_title="GPT-Chatbot",
    page_icon="🤖",
    layout="centered"
)


# initlize chat session
if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]
    
# streamlit page title
st.title("🤖 GPT-CHATBOT")

# display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
# input fild for user's message
user_prompt=st.chat_input("Ask Your Quaries...")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role":"user","content":user_prompt})
    
    # send user's message to gpt for response
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {'role':"system","content":"You are helpful assistent"},
            *st.session_state.chat_history
        ]
    )
    
    assistent_response=response.choices[0].message.content
    st.session_state.chat_history.append({"role":"assistent","content":assistent_response})

    # display
    with st.chat_message("assistant"):
        st.markdown(assistent_response)


