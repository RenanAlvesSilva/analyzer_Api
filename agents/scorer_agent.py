from agno.agent import Agent
from core.config import gemini_model
import re


class ScorerAgent:
    def __init__(self):
        self.agent = Agent(
            name= "ScorerAgent",
            role = "Especialista em ranking de candidatos",
            description = "Gerar um score entre 0 a 100 para um candidato",
            model = gemini_model
        )
        
    def run (self, tech_analysis: str, hr_analysis: str) -> int:
        prompt = f"""
        ANÁLISE TÉCNICA:
        {tech_analysis}
        
        ANÁLISE RH:
        {hr_analysis}
        
        Gere APENAS um número inteiro de 0 a 100 representando o score final.
        """
        result= self.agent.run(prompt)
        if hasattr(result, 'content'):
            text = result.content
        elif hasattr(result, 'text'):
            text = result.output_text
        else:
            text = str(result)
        
        match = re.search(r"\d+", text)
        
        if not match:
            return 0
        
        score = int(match.group())
        return min(max(score, 0), 100)