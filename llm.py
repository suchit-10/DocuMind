import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_answer(question, relevant_chunks):
    context = "\n\n".join(relevant_chunks)
    
    prompt = f"""You are a helpful document assistant. Use the context below to answer the question.

- If it's a greeting or general conversation (like "hi", "hello", "how are you"), respond naturally and friendly.
- If the question is about the document, answer using the context.
- If the answer is not in the context, say "This information is not available in the document."

Context:
{context}

Question: {question}
"""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content
