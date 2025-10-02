import os
import streamlit as st
from dotenv import load_dotenv
from huggingface_hub import login
from sentence_transformers import SentenceTransformer
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
import validators

# Load environment variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# Log in to Hugging Face
login(token=hf_token)

# Path to store the local model
LOCAL_MODEL_PATH = "models/all-MiniLM-L6-v2"

# --- Download model if not exists ---
if not os.path.exists(LOCAL_MODEL_PATH):
    st.info("Downloading embedding model. This may take a minute...")
    os.makedirs(LOCAL_MODEL_PATH, exist_ok=True)
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    model.save(LOCAL_MODEL_PATH)
    st.success("✅ Model downloaded and saved locally.")
else:
    # Load model from local path
    model = SentenceTransformer(LOCAL_MODEL_PATH)
    st.info("Loaded embedding model from local cache.")

# --- Streamlit UI ---
st.set_page_config(page_title="Website Chatbot", layout="wide")
st.title("🌐 Website Chatbot with Gemini + Hugging Face")

url_input = st.text_input("Enter a website URL:")

if st.button("Process Website"):
    if not validators.url(url_input):
        st.error("❌ Please enter a valid URL.")
    else:
        with st.spinner("Fetching and processing content..."):
            try:
                loader = UnstructuredURLLoader(urls=[url_input])
                docs = loader.load()
                text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
                splits = text_splitter.split_documents(docs)

                embeddings = HuggingFaceEmbeddings(model_name=LOCAL_MODEL_PATH)
                vectorstore = FAISS.from_documents(splits, embeddings)

                st.session_state["vectorstore"] = vectorstore
                st.session_state["current_url"] = url_input
                st.success("✅ Website processed successfully! Now you can ask questions below.")
            except Exception as e:
                st.error(f"Error processing website: {e}")

if "vectorstore" in st.session_state:
    st.markdown(f"**Chatting about:** {st.session_state['current_url']}")
    user_question = st.text_input("Ask a question about this website:")
    if st.button("Get Answer"):
        if user_question.strip() == "":
            st.warning("Please enter a question.")
        else:
            with st.spinner("Thinking..."):
                try:
                    llm = llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
                    qa = RetrievalQA.from_chain_type(
                        llm=llm,
                        retriever=st.session_state["vectorstore"].as_retriever(),
                        chain_type="stuff"
                    )
                    answer = qa.run(user_question)
                    st.write("🤖 Bot:", answer)
                except Exception as e:
                    st.error(f"Error generating answer: {e}")
