import streamlit as st
from io import StringIO
import requests

st.title("JOB Application....")
st.write("Upload your resume here")
uploaded_file=st.file_uploader("upload your resume here",type=['txt','doc','pdf'])

if uploaded_file:
    try:
        if st.button("upload the file"):
            with st.spinner("uploading this file"):
                files={
                    "file":(uploaded_file.name,uploaded_file.getvalue(),uploaded_file.type)
                }
                response=requests.post("http://127.0.0.1:8000/uploadfile/",files=files)

            if response.status_code==200:
                st.success("Uploaded successfully")
            else:
                st.error("upload file",response.status_code)
            with st.spinner("file is evaluatiog"):
                data=response.json()
                st.write("response:",data['result'])
                print(data)
    except Exception as e:
        st.error(f"Upload failed. Status code: {response.status_code}")

    


