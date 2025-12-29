#  Generic Web RAG Architecture

## Objective
I will be building a web app which will - 
- Allow user to upload any pdf file as a knowledge source
- Once file is uploaded, user can access chatbot to ask questions
- Chatbot will read the file as a knowledge tool and answer the question asked by user

## Methodology
I will use 
- Retreival Augmented Generation (RAG) pipelines to 
    - read/load the file as document
    - Split the file into chuncks
    - Generate embeddings
    - Store it as vectors in vector db
    - Retreive context when user query is fired

I will use
- **Langchain** library for implemeting RAG pipelines
- **Streamlit** library for app front-end building
- **Azure Blob storage** to store pdf files temp
- Vector DB?

## Architecture Diagram