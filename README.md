# Q&A RAG LLM Demo

This project demonstrates a Retrieval-Augmented Generation (RAG) system for question-answering. It allows users to upload documents (PDF, DOCX, TXT) and use a local LLM to get grounded answers.

## Note: Fine-tuning will be demonstrated later.

# Key Features

- Local LLM with Ollama: Uses Ollama to run a powerful open-source LLM (Llama 2) directly on your CPU, which removes the need for cloud-based APIs or an NVIDIA GPU.

- Multi-File RAG System: An interactive web application that can process and answer questions from PDF, DOCX, and TXT files you upload.

- Streamlit User Interface: A simple and clean web interface built with Streamlit for a great user experience.

# 🛠️ How to Run the Application (Locally)

### Prerequisites

`Git`

`Python 3.10+`

`Ollama (Windows Installer)`

`VS Code`

# Step-by-Step Instructions

Clone the Repository:

git clone [https://github.com/dashvanth/Q_A_RAG_LLM.git](https://github.com/dashvanth/Q_A_RAG_LLM.git)
`cd Q_A_RAG_LLM`

Install Ollama and Download the LLM:
Download and install the Windows version of Ollama from the official website. Then, open your terminal and download the Llama 2 model:

`ollama pull llama2`

Install Python Libraries:
Run this command in your terminal to install all the necessary libraries from the requirements.txt file.

`pip install -r requirements.txt`

Run the Ollama Server:
Open a separate terminal window and run this command. This needs to be running in the background for the app to work.

`ollama serve`

Run the Streamlit App:
In your original terminal, start the web application.

`streamlit run app.py`

### made with &hearts; by Dashvanth
