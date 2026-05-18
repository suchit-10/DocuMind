from sentence_transformers import SentenceTransformer
import streamlit as st

@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

def get_embeddings(chunks):
    model = load_model()
    return model.encode(chunks, batch_size=32, show_progress_bar=False).tolist()
