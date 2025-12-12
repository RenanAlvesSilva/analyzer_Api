from fastapi import FastAPI, HTTPException
from schemas.rank import RankRequestSchema
from agents.orchestrator import RankingOrchestrator


app = FastAPI(
    title = "Applicant Tracking System - ATS API",
    description = "API para ranqueamento de candidatos com base em descrições de vagas utilizando",
    swagger_ui_parameters={"defaultModelsExpandDepth": -1},
    version = "1.0.0"
)
orchestrator =  RankingOrchestrator()


@app.post("/api/v1/rank-candidates")
async def rank_candidates(payload: RankRequestSchema):
    try:
        ranked = orchestrator.rank(
            job = payload.model_dump()['job'],
            candidates = payload.model_dump()['candidates'],
        )
        
        return {
            "job_title": payload.job.title,
            "total_candidates": len(payload.candidates),
            "top_k": payload.top_k,
            "ranked": ranked[:payload.top_k],
        }
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
