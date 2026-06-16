import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from llama_index.readers.file import PDFReader 
from llama_index.core.node_parser import SentenceSplitter

load_dotenv()

EMBED_MODEL = "gemini-embedding-2"
EMBED_DIM = 768  

splitter = SentenceSplitter(chunk_size=1000, chunk_overlap=200)

def load_and_chunk_pdf(file_path):
    docs = PDFReader().load_data(file_path)
    texts = [d.text for d in docs if getattr(d, 'text', None)]
    chunks = []
    for t in texts:
        chunks.extend(splitter.split_text(t))
    return chunks

def embed_texts(texts: list[str]) -> list[list[float]]:
    gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    all_vectors = []
    batch_size = 50  # Safe batch boundary to avoid API limits
    
    # Process text lists in iterations of 50 chunks max
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        
        response = gemini_client.models.embed_content(
            model=EMBED_MODEL,
            contents=batch,
            config=types.EmbedContentConfig(output_dimensionality=EMBED_DIM)
        )
        
        batch_vectors = [item.values for item in response.embeddings]
        all_vectors.extend(batch_vectors)
        
    return all_vectors