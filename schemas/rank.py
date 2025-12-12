from pydantic import BaseModel 
from typing import List, Literal


class JobSchema(BaseModel):
    title: str
    description: str
    requirements: List[str]
    

class CandidateSchema(BaseModel):
    type: Literal["pdf", "text"]
    content: str
    

class RankRequestSchema(BaseModel):
    job: JobSchema
    candidates: List[CandidateSchema]
    top_k: int = 10