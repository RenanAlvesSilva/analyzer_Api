from agno.agent import Agent
from core.config import gemini_model


class HrAgent:
    def __init__(self):
        self.agent = Agent(
            name = "HrAgent",
            role = "Analista de perfil comportamental",
            description = "Avaliar perfil comportamental do candidato resumidamente.",
            model = gemini_model
        )
        
    def run (self, resume_text: str) -> str:
        prompt = f"""
        Analise o perfil comportamental deste candidato com base no currículo (RESUMA EM 3 LINHAS NO MÁXIMO):
        {resume_text}
        """
        result = self.agent.run(prompt)
        return self._clean(result)
    
    def _clean(self,result):
        if hasattr(result, "content"):
            text = result.content
        elif hasattr(result, "output_text"):
            text = result.output_text
        else:
            text = str(result)
        return text.strip()