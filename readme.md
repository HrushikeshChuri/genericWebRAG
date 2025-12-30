#  Generic RAG chatbot

## Objective
Building a web app which will - 
- Allow user to upload any pdf file as a knowledge source
- Once file is uploaded, user can access chatbot to ask questions
- Chatbot will read the file as a knowledge tool and answer the question asked by user
- Will delete uploaded file once clicked on clear session

## Methodology
- Retreival Augmented Generation (RAG) pipelines to 
    - read/load the file as document
    - Split the file into chuncks
    - Generate embeddings
    - Store it as vectors in vector db
    - Retreive context when user query is fired
- **Langchain** library for implemeting RAG pipelines
- **Streamlit** library for app front-end building


## How to use this repo?
1. Download all files and folder to local
1. Open downloaded folder in VS code (Or any other IDE)
1. Create new file `.env` and add below API key value to access LLM from huggingface
- `API_KEY = "YOUR_API_KEY"`
1. Create Virtual Environment
1. Install dependencies using command `pip install -r requirements.txt`
1. Run app using command `streamlit app.py`
