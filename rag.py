import json
import os

<<<<<<< HEAD
import numpy
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() #by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL       = os.getenv("EMBED_MODEL")
KB_FOLDER         = os.getenv("KB_FOLDER")
VECTOR_STORE_FILE = os.getenv("VECTOR_STORE_FILE")


#Get the embedding of a text from Embedding model
def get_embedding(text):
    response = client.embeddings.create(
        model=EMBED_MODEL,
        input=text
    )
    return response.data[0].embedding

#Get the cosine similarity between two vectors
def cosine_similarity(A, B):
    dot_prod = numpy.dot(A, B)
    norm_a = numpy.linalg.norm(A)
    norm_b = numpy.linalg.norm(B)
    return dot_prod / (norm_a * norm_b)

#Load the documents
def load_documents(folder=KB_FOLDER):
    documents = []
    
=======
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def resolve_existing_path(env_name, *fallbacks):
    configured = os.getenv(env_name, "").strip()
    candidates = []
    if configured:
        candidates.append(configured)
        if not os.path.isabs(configured):
            candidates.append(os.path.join(BASE_DIR, configured))
            candidates.append(os.path.join(BASE_DIR, "Code Snippets", configured))
    for fallback in fallbacks:
        if fallback:
            candidates.append(fallback)
    for candidate in candidates:
        if candidate and os.path.exists(candidate):
            return candidate
    return fallbacks[0] if fallbacks else None


def resolve_kb_folder():
    return resolve_existing_path(
        "KB_FOLDER",
        os.path.join(BASE_DIR, "Code Snippets", "Knowledge_Based"),
        os.path.join(BASE_DIR, "Knowledge_Based"),
    )


def resolve_vector_store_file():
    return resolve_existing_path(
        "VECTOR_STORE_FILE",
        os.path.join(resolve_kb_folder(), "vector_store.json"),
    )


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

EMBED_MODEL = os.getenv("EMBED_MODEL")
KB_FOLDER = resolve_kb_folder()
VECTOR_STORE_FILE = resolve_vector_store_file()


def get_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBED_MODEL"),
        input=text,
    )
    return response.data[0].embedding


def cosine_similarity(a, b):
    dot_prod = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_prod / (norm_a * norm_b)


def load_documents(folder=None):
    folder = folder or KB_FOLDER
    document = []

    if not os.path.isdir(folder):
        return document

>>>>>>> 1fccc0517d6a2ea73e93cbe41e86caecf6b65151
    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue

        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8") as f:
<<<<<<< HEAD
            documents.append(
                {
                    "source": filename,
                    "text":f.read(),
                }
            )
        
    return documents

#Add embeddings in the chunks
def add_embeddings(chunks):
    for chunk in chunks:
        vector = get_embedding(chunk["text"])
        chunk["vector"] = vector
    
    return chunks
    
# Takes one file and create multiple chunks from it. One Section = One Chunk
def chunk_document(document):
    chunks = []

=======
            document.append({
                "source": filename,
                "text": f.read(),
                "embedding": None,
            })
    return document


def add_embedding(chunks):
    for chunk in chunks:
        if "vector" not in chunk or chunk["vector"] is None:
            chunk["vector"] = get_embedding(chunk["text"])
    return chunks


def chunk_document(document):
    chunks = []
>>>>>>> 1fccc0517d6a2ea73e93cbe41e86caecf6b65151
    chunk_id = 0
    for part in document["text"].split("\n\n"):
        part = part.strip()
        if part:
<<<<<<< HEAD
            chunks.append(
                {
                    "source": document["source"],
                    "chunk_id": chunk_id,
                    "text": part,
                }
            )
            chunk_id += 1
    
    return chunks

#loads the knowledge base and create chunks from each document
def create_chunks():
    documents = load_documents()
    chunks = []

    for document in documents:
        chunks.extend(chunk_document(document))

=======
            chunks.append({
                "source": document["source"],
                "chunk_id": chunk_id,
                "text": part,
            })
            chunk_id += 1
    return chunks


def create_chunks():
    chunks = []
    for document in load_documents():
        chunks.extend(chunk_document(document))
>>>>>>> 1fccc0517d6a2ea73e93cbe41e86caecf6b65151
    return chunks


def save_vector_store(chunks):
<<<<<<< HEAD
    with open(VECTOR_STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=4)

def load_vector_store():
    with open(VECTOR_STORE_FILE, "r", encoding="utf-8") as f:
        return json.load(f) #returns the chunks

def load_chunks():
    if os.path.exists(VECTOR_STORE_FILE):
        chunks = load_vector_store()
        print(f"Loaded {len(chunks)} chunks from the {VECTOR_STORE_FILE}")
    else:
        chunks = create_chunks()
        chunks = add_embeddings(chunks)
        save_vector_store(chunks)
        print(f"Created and embedded {len(chunks)} chunks and saved to {VECTOR_STORE_FILE}")

    return chunks

chunks = load_chunks()

#Search method to search the top_k chunks for a user_query
def search(query, top_k=3):
    query_vector = get_embedding(query)

    results = []
    for chunk in chunks:
        score = cosine_similarity(query_vector, chunk["vector"])
        results.append(
            {
                "score" : float(score),
                "source": chunk["source"],
                "chunk_id": chunk["chunk_id"],
                "text": chunk["text"],
                "size": len(chunk["text"])
            }
        )

    results.sort(key=lambda rec: rec["score"], reverse=True)
    return results[:top_k]
=======
    folder = os.path.dirname(VECTOR_STORE_FILE)
    if folder and not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)
    with open(VECTOR_STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=4)


def load_vector_store():
    if not os.path.exists(VECTOR_STORE_FILE):
        return []
    with open(VECTOR_STORE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_chunks():
    chunks = load_vector_store()
    if chunks:
        return chunks

    chunks = create_chunks()
    if chunks:
        chunks = add_embedding(chunks)
        save_vector_store(chunks)
    return chunks


def search(query, chunks=None, top_k=3):
    if isinstance(chunks, int):
        top_k = chunks
        chunks = None

    if chunks is None:
        chunks = load_chunks()

    if not chunks:
        return []

    try:
        query_vector = get_embedding(query)
    except Exception:
        return []

    scored = []
    for chunk in chunks:
        if "vector" not in chunk or chunk["vector"] is None:
            chunk["vector"] = get_embedding(chunk["text"])
        score = cosine_similarity(query_vector, chunk["vector"])
        scored.append({
            "score": float(score),
            "source": chunk["source"],
            "chunk_id": chunk.get("chunk_id", 0),
            "text": chunk["text"],
            "size": len(chunk["text"]),
        })

    scored.sort(key=lambda rec: rec["score"], reverse=True)
    return scored[:top_k]
>>>>>>> 1fccc0517d6a2ea73e93cbe41e86caecf6b65151
