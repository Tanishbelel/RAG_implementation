import pydantic

class RAGChunkAndSearch(pydantic.BaseModel):
   chunks: list[str]
   source_id: str = None

class RAGUpsertResult(pydantic.BaseModel):
   ingested: int

class RAGSearchResult(pydantic.BaseModel):
    contexts: list[str]
    sources: list[str]  

class RAGQueryResult(pydantic.BaseModel):
    answers: str
    sources: list[str]
    num_contects: int