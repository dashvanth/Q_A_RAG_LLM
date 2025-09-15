import streamlit as st
import faiss
import os
from io import BytesIO
from docx import Document
from langchain_community.document_loaders import WebBaseLoader
from PyPDF2 import PdfReader
from langchain.chains import RetrievalQA
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain_core.documents import Document as LC_Document

def process_input(input_type, input_data):
    """Processes different input types and returns a vectorstore."""
    documents = []
    
    # Handle uploaded files
    if input_type in ["PDF", "Text", "DOCX", "TXT"]:
        # Streamlit file_uploader returns a SpooledTemporaryFile
        file_bytes = BytesIO(input_data.read())
        file_extension = os.path.splitext(input_data.name)[1].lower()

        if file_extension == ".pdf":
            pdf_reader = PdfReader(file_bytes)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            documents = [LC_Document(page_content=text)]
        elif file_extension in [".docx", ".doc"]:
            doc = Document(file_bytes)
            text = ""
            for para in doc.paragraphs:
                text += para.text
            documents = [LC_Document(page_content=text)]
        elif file_extension == ".txt":
            text = file_bytes.read().decode('utf-8')
            documents = [LC_Document(page_content=text)]
        else:
            raise ValueError("Unsupported file type.")
    
    # Handle text area input
    elif input_type == "Text" and isinstance(input_data, str):
        documents = [LC_Document(page_content=input_data)]

    # Handle Link input
    elif input_type == "Link" and isinstance(input_data, str):
        loader = WebBaseLoader(input_data)
        documents = loader.load()
    
    if not documents:
        st.error("Document content could not be loaded. Please try again.")
        return None

    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    texts = text_splitter.split_documents(documents)

    # Use Ollama for embeddings (runs on CPU)
    ollama_embeddings = OllamaEmbeddings(model="llama2")
    vector_store = FAISS.from_documents(texts, ollama_embeddings)
    return vector_store

def answer_question(vectorstore, query):
    """Answers a question based on the provided vectorstore."""
    # Use Ollama for the LLM (runs on CPU)
    llm = Ollama(model="llama2")
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever(), chain_type="stuff")
    answer = qa.run(query)
    return answer

def main():
    st.title("RAG Q&A App")
    input_type = st.selectbox("Input Type", ["PDF", "Text", "DOCX", "TXT", "Link"]) 
    input_data = None
    
    if input_type in ['PDF', 'TXT', 'DOCX']:
        input_data = st.file_uploader(f"Upload a {input_type.upper()} file", type=[input_type.lower()])
    elif input_type == "Text":
        input_data = st.text_area("Enter the text")
    elif input_type == "Link":
        input_data = st.text_input("Enter a URL")

    if st.button("Proceed") and input_data:
        try:
            st.session_state["vectorstore"] = process_input(input_type, input_data)
            st.success("Document processed successfully!")
        except Exception as e:
            st.error(f"An error occurred: {e}")

    if "vectorstore" in st.session_state:
        query = st.text_input("Ask your question")
        if query and st.button("Submit"):
            answer = answer_question(st.session_state["vectorstore"], query)
            st.write(answer)

if __name__ == "__main__":
    main()
