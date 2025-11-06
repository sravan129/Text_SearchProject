import os
from langchain_community.chat_models import ChatOllama
import streamlit as st

llm=ChatOllama(model="gemma:2b")

st.title="Ask any question"
question=st.text_input("enter the question:")
answer=llm.invoke(question)
st.write(answer.content)