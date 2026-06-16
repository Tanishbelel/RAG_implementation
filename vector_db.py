from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

class QdrantStorage:
    def __init__(self, url = "http://localhost:6333", collection = "docs", dim = 768):
        self.client = QdrantClient(url=url, timeout=30)
        self.collection = collection
        
        if not self.client.collection_exists(self.collection):
            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(size=dim, distance=Distance.COSINE)
            )

    def upsert(self, ids, vectors, payloads):
        points = [
            PointStruct(id=pt_id, vector=pt_vec, payload=pt_pay) 
            for pt_id, pt_vec, pt_pay in zip(ids, vectors, payloads)
        ]
        
        self.client.upsert(
            collection_name=self.collection,
            points=points
        )
        
    def search(self, query_vector, top_k: int=5):
        # 1. Swapped out self.client.search for self.client.query_points
        response = self.client.query_points(
            collection_name=self.collection,
            query=query_vector,       # Passed using the new 'query' parameter
            with_payload=True,
            limit=top_k
        )
        
        contexts = []
        sources = set()  
        
        # 2. Iterate through response.points instead of direct response results
        for point in response.points:
            payload = getattr(point, 'payload', None) or {}
            text = payload.get('text', '')
            source = payload.get('source', '')
            if text:
                contexts.append(text)
                if source:
                    sources.add(source)
                    
        return {"contexts": contexts, "sources": list(sources)}