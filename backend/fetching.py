import os
from pypdf import PdfReader
folder_path = "Database"


def Fetch_fol(folder_path):
    if os.path.exists(folder_path):
        pdf_files = []
        for f in os.listdir(folder_path):
            pdf_files.append(f)
        text=""
        for f in pdf_files:
            if f.endswith(".pdf"):
                print(f)
                reader=PdfReader(f'Database/{f}')
                for p in range(len(reader.pages)):
                    page=reader.pages[p]
                    text+=page.extract_text()
        return text     
    else:
        return {
            "There is no file exist in the Database"
        }
       