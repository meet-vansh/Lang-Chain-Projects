import os
from google import genai
from dotenv import load_dotenv
import streamlit as st

st.title('Basic ChatBot')

load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY')
)


if 'message' not in st.session_state:
    st.session_state.message=[]

for msg in st.session_state.message:
    with st.chat_message(msg['role']):
        st.markdown(msg['content'])

prompt=st.chat_input("Enter Promt")

if prompt:

    st.session_state.message.append({
        'role':'user',
        'content':prompt
    })

    with st.chat_message('user'):
        st.markdown(prompt)

    response=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=list(map(lambda msg:f"{msg['role']} : {msg['content']}",st.session_state.message))
    )
    st.session_state.message.append({
        'role':'ai',
        'content':response.text
    })

    with st.chat_message('ai'):
        st.markdown(response.text)