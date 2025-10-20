import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import GPT4AllEmbeddings

# 1️⃣ Charger les clés API depuis .env
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("❌ GOOGLE_API_KEY manquante dans le fichier .env")

# 2️⃣ Connexion à la base vectorielle (Chroma DB) avec embeddings CPU
embeddings = GPT4AllEmbeddings(
    model="ggml-gpt4all-j-v1.3-groovy.bin",  # fichier du modèle local
    n_ctx=512,
    backend="cpu"
)

vectordb = Chroma(
    persist_directory="vectorstore",
    embedding_function=embeddings
)

retriever = vectordb.as_retriever(search_kwargs={"k": 3})

# 3️⃣ LLM + Prompt pour répondre directement à la question
answer_prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a telecommunications expert. ONLY answer questions that are directly related to telecommunications using the context below.



Context:
{context}

Question:
{question}

Answer:
"""
)

# ✅ Modèle corrigé
answer_llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",  # modèle stable et disponible
    temperature=0,
    google_api_key=GOOGLE_API_KEY
)

qa_chain = RetrievalQA.from_chain_type(
    llm=answer_llm,
    retriever=retriever,
    chain_type_kwargs={"prompt": answer_prompt}
)

# 4️⃣ Fonction principale du chatbot
def chatbot(user_question, chat_history=""):
    answer = qa_chain.run(user_question)

    # Mettre à jour l'historique du chat
    chat_history += f"\nUser: {user_question}\nBot: {answer}"

    return answer, chat_history
