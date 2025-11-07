from fastapi import FastAPI,UploadFile,File
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
from pypdf import PdfReader
from fetching import Fetch_fol,folder_path
from main import llm_response



app =FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/uploadfile/")
async def upload_file(file:UploadFile=File(...)):
    print("file_name: ",file.filename)
    print("file_content: ",file.content_type)
    content=await file.read()
    file_location=os.path.join(r"C:\\Users\\DAKSH\\job_authentication\\backend\\Database",file.filename)
    with open(file_location,"wb") as f:
        f.write(content)
    text=Fetch_fol(folder_path)
    result=llm_response(text)
    return {
        "result":result
    }
    


