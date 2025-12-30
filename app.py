import streamlit as st
from datetime import datetime
import helpers as hp #import all helper functions

st.header("Generic RAG chatbot")

# Create session variables
if 'uploaded_file_name' not in st.session_state:
    st.session_state['uploaded_file_name'] = ''

if 'uploaded_file_path' not in st.session_state:
    st.session_state['uploaded_file_path'] = ''

if 'vector_derectory' not in st.session_state:
    st.session_state['vector_derectory'] = ''

# Create a new form for uploading file for context
with st.form("file_upload_form"):

    uploaded_file = st.file_uploader("Upload a PDF file as knowledge base:",
                        accept_multiple_files=False,
                        type=["pdf"],
                    )

    file_upload_status = st.form_submit_button("Upload File")

# Actions to perform on upload button        
if file_upload_status and uploaded_file is not None:    
    file_path = hp.upload_file_to_local(uploaded_file) # upload file to local directory
    split_file = hp.split_document(file_path) # Split file
    vector_directory = hp.generate_and_store_embeddings(split_file,file_path,uploaded_file.name) # load and save vector database
    # Add session state
    st.session_state['uploaded_file_name'] = uploaded_file.name
    st.session_state['uploaded_file_path'] = file_path
    st.session_state['vector_derectory'] = vector_directory
    st.success(f"✅ File uploaded succefully and embedding are generated! Uploaded file: {uploaded_file.name} successfully. Please go ahead and ask questions to chatbot.")

# Create chatbot to get user query
user_prompt = st.chat_input("Ask anything!")
if user_prompt:
    response = hp.retrieve_context(st.session_state.vector_derectory,user_prompt)
    st.write(response)


# Clear session variables and delete uploaded files
if st.button("Clear session"):
    delete_status = hp.delete_files(st.session_state.uploaded_file_name,st.session_state.uploaded_file_path)
    for key in st.session_state.keys():
        del st.session_state[key]
    
    if delete_status:
        st.success("✅ Successfully deleted uploaded files and sessions are cleared!")
    else:
        st.error("❌Error while deleting file!")