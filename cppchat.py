import streamlit as st
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# ------------------------------
# Streamlit Page Configuration
# ------------------------------
st.set_page_config(
    page_title="C++ Chatbot",
    page_icon="💻",
    layout="wide"
)

st.title("💻 C++ Chatbot")
st.write("Ask any question about C++.")

# ------------------------------
# Load and Create Vector Database
# ------------------------------
@st.cache_resource
def load_vector_db():
    # Load text file
    loader = TextLoader("cppTextData.txt", encoding="utf-8")
    documents = loader.load()

    # Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )

    docs = splitter.split_documents(documents)

    # Create Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create FAISS Vector Store
    db = FAISS.from_documents(docs, embeddings)

    return db

# Load Database
db = load_vector_db()

# ------------------------------
# User Input
# ------------------------------
question = st.text_input("Enter your C++ question")

# ------------------------------
# Search Button
# ------------------------------
if st.button("Search"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        results = db.similarity_search(question, k=3)

        st.subheader("Relevant Information")

        if len(results) == 0:
            st.error("No matching information found.")
        else:
            for i, doc in enumerate(results, start=1):
                st.markdown(f"### Result {i}")
                st.write(doc.page_content)
                st.divider()