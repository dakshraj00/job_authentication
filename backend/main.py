from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from fetching import folder_path
from fetching import Fetch_fol


load_dotenv()
llm=ChatOpenAI(temperature=0)

def llm_response(resume_text:str):
    messages=[
        SystemMessage(content=
                    "You are a hiring manages of xyz tech company you need a " \
                    "decent software enginner for internship read the the resume " \
                    "and answer in yes or no and also give the reasons"
                    ),
        HumanMessage(content=resume_text)  
    ]
    res=llm.invoke(messages)
    result=res.content
    return result

