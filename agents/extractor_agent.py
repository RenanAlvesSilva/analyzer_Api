from agno.agent import Agent
from agno.tools.file import FileTools
from core.config import gemini_model


class ExtractorAgent:
    def __init__(self):
        self.agent = Agent(
            name= "Extractor",
            role = "Especialista em extração e limpeza de texto",
            description = "Extrair o conteúdo de um currículos em PDF ou texto.",
            model = gemini_model,
            tools = [FileTools()]
        )
    
    def run(self, candidate_type: str, content: str) -> str:
        
        if candidate_type == "pdf":
            prompt = f"Leia e extraia apenas o texto relevante deste currículo: {content}"
        else:
            prompt = f"Limpe e normalize o seguinte currículo de texto: {content}"

        return self.agent.run(prompt)