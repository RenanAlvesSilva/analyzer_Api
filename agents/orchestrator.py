from .extractor_agent import ExtractorAgent
from .tech_agent import TechAgent 
from .hr_agent import HrAgent 
from .scorer_agent import ScorerAgent
import asyncio


class RankingOrchestrator:
    def __init__(self):
        self.extractor_agent = ExtractorAgent()
        self.tech_agent = TechAgent()
        self.hr_agent = HrAgent()
        self.scorer_agent = ScorerAgent()
    
    
    def _extract_text(self, result):
        if hasattr(result, "content"):
            return result.content 
        elif hasattr(result, "output_text"):
            return result.output_text
        return str(result)
    
    def _process_single_candidate(self, candidate, job_text):
        
        resume_raw = self.extractor_agent.run(candidate['type'], candidate['content'])
        resume_text = self._extract_text(resume_raw)
        
        
        tech_res = self.tech_agent.run(resume_text, job_text)
        hr_res = self.hr_agent.run(resume_text)

        tech_text = self._extract_text(tech_res)
        hr_text = self._extract_text(hr_res)
        
      
        score_res = self.scorer_agent.run(tech_text, hr_text)
        score_value = int(self._extract_text(score_res))

        return {
            "score": score_value,
            "tech_analysis": tech_text,
            "hr_analysis": hr_text,
            "source_type": candidate['type']
        }
    def rank(self, job: dict, candidates: list):
        
        job_text = f"""
        Título: {job['title']}
        Descrição: {job['description']}
        Requisitos: {', '.join(job['requirements'])}
        """
        
        results = []
        for c in candidates:
            results.append(self._process_single_candidate(c, job_text))
        
       
        ranked = sorted(results, key=lambda x: x['score'], reverse=True)
        return ranked