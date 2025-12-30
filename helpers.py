import os
from dotenv import load_dotenv

from datetime import datetime
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_community.vectorstores import FAISS
import sentence_transformers
from openai import OpenAI
import shutil

load_dotenv()

def upload_file_to_local(uploadedFile):
    
    current_datetime = datetime.now()

    folderName = str(current_datetime).replace("-","").replace(":","").replace(" ","").replace(".","")

    base_path = "data"

    directory_name = os.path.join(base_path,folderName)

    if not os.path.exists(directory_name):
        os.makedirs(directory_name)

    file_path = os.path.join("data",folderName,uploadedFile.name)

    with open(file_path, "wb") as f:
        f.write(uploadedFile.getbuffer())

    return file_path

def clear_uploaded_file(file_name):
    try:
        if os.path.exists(file_name):
            os.remove(file_name)
        return True
    except:
        return False
    
def split_document(file_path):
    pdf_file = file_path
    pdf_loader = PyPDFLoader(pdf_file, mode="page")
    pdf_pages = pdf_loader.load()
    pdf_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    pdf_splitted = pdf_splitter.split_documents(pdf_pages)

    return pdf_splitted

def generate_and_store_embeddings(pdf_splitted,file_path,file_name):
    vector_base_directory = file_path.replace(file_name,"")
    vector_directory = os.path.join(vector_base_directory,"vectorDB")
    EmbeddingModel = HuggingFaceBgeEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    VectoreStore = FAISS.from_documents(pdf_splitted,EmbeddingModel)
    VectoreStore.save_local(vector_directory)

    return vector_directory

def retrieve_context(vector_directory, user_query):
    EmbeddingModel = HuggingFaceBgeEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        encode_kwargs={"normalize_embeddings": True}
    )

    VectorStore = FAISS.load_local(
        vector_directory,
        EmbeddingModel,
        allow_dangerous_deserialization=True
    )

    API_KEY = os.environ.get("API_KEY")

    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=API_KEY,
    )

    # 1. Embed the query
    # query_embedding = EmbeddingModel.embed_query(user_query)

    # 2. Retrieve top k
    results = VectorStore.similarity_search(user_query, k=3)

    # 3. Combine context
    context_doc = "\n\n".join([doc.page_content for doc in results])

    system_message = "You are and helpful assistent who will read the context given and give thoughtful answer to user query."

    user_message_template = """
    <Context>
    Here are some documents relevant to the question mentioned below.
    {context}
    </Context>
    <Question>
    {question}
    </Question>
    """

    # 4. Define prompt
    prompt_text = [
        {'role': 'system', 'content': system_message},
        {'role': 'user', 'content': user_message_template.format(
            context=context_doc,
            question=user_query
        )
        }
    ]


    completion = client.chat.completions.create(
        model="meta-llama/Llama-3.1-8B-Instruct:novita",
        messages=prompt_text,
        temperature=0
    )

    return completion.choices[0].message.content

def delete_files(file_name,file_path):
    root_path = file_path.replace(file_name,"")
    try:
        shutil.rmtree(root_path)
        return True
    except:
        return False