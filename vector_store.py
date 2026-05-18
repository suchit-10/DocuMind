import chromadb

client = chromadb.PersistentClient(path="./db")

def save_chunks(chunks, embeddings, collection_name="pdf_collection"):
    try:
        client.delete_collection(collection_name)
    except:
        pass
    
    collection = client.create_collection(collection_name)
    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=[str(i) for i in range(len(chunks))]
    )
    return collection

def search_chunks(query_embedding, collection_name="pdf_collection", top_k=3):
    collection = client.get_collection(collection_name)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )
    return results['documents'][0]
