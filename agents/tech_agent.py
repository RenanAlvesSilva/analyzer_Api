from agno.agent import Agent
from core.config import gemini_model


class TechAgent:
    def __init__(self):
        self.agent = Agent(
            name = "TechAgent",
            role = "Analista técnico de currículos",
            description = "Gerar apenas pontos fortes e fracos técnicos.",
            model = gemini_model
        )
        
    def run (self, resume_text: str, job_text: str) -> str:
        prompt = f"""
         VAGA:
         {job_text}
         
         CURRÍCULO:
        {resume_text}
        
        RESPONDA SOMENTE NO FORMATO A SEGUIR (SEM EXPLICAÇÕES):
        
        FORTES:
        - item
        - item
        
        FRACOS:
        - item
        - item
        """
        result = self.agent.run(prompt)
        return self._clean(result)
    
    def _clean(self, result):
            if hasattr(result, "content"):
                text = result.content
            elif hasattr(result, "output_text"):
                text = result.output_text
            else:
                text = str(result)
            return text.strip()

