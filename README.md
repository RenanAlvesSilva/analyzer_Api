🧠 Analyzer API
ATS Inteligente para Análise e Ranqueamento de Currículos

A Analyzer API é um microserviço desenvolvido em FastAPI que utiliza Inteligência Artificial para analisar, pontuar e ranquear currículos com base nos requisitos de uma vaga.

A API foi projetada para ser agnóstica de frontend, permitindo fácil integração com qualquer sistema de recrutamento, site corporativo, HRTech ou aplicação interna.

✨ Principais Funcionalidades

📄 Aceita currículos em PDF ou texto puro

🧠 Análise semântica via IA

🏆 Ranqueamento automático de candidatos

🔌 Arquitetura de microserviço

🚀 Pronta para MVP e futura escala

🏗️ Arquitetura Geral

Cliente (Site / Sistema RH)
        ↓
FastAPI (Analyzer API)
        ↓
Agentes de IA (Agno / Gemini)
        ↓
Ranking e Resposta Estruturada


📁 Estrutura de Pastas

ANALYZER_API/
│
├── agents/                 # Agentes de IA (extração, análise técnica, HR, score)
│   ├── extractor_agent.py
│   ├── tech_agent.py
│   ├── hr_agent.py
│   └── scorer_agent.py
│
├── core/                   # Configurações centrais
│   └── settings.py
│
├── db/                     # Camada de persistência (opcional / futura)
│   └── base.py
│
├── models/                 # Modelos internos de domínio
│   └── ranking.py
│
├── schemas/                # Schemas Pydantic (request/response)
│   ├── job.py
│   ├── candidate.py
│   └── ranking.py
│
├── main.py                 # Entry point da aplicação FastAPI
│
├── Dockerfile              # Dockerfile para execução em container
├── pyproject.toml          # Configuração do projeto (uv)
├── uv.lock                 # Lockfile de dependências
├── .env                    # Variáveis de ambiente
├── .python-version         # Versão do Python
└── README.md               # Documentação


🧩 Estrutura de Código (Visão Lógica)
🔹 agents/

Responsável por toda interação com IA:

ExtractorAgent → extrai texto de PDF ou recebe texto bruto

TechAgent → analisa aderência técnica à vaga

HrAgent → avalia aspectos comportamentais e gerais

ScorerAgent → gera pontuação final (score)

🔹 Orquestração

Os agentes são coordenados por um orchestrator, responsável por:

Processar múltiplos currículos

Executar agentes em sequência

Normalizar respostas

Retornar ranking final


⚙️ Variáveis de Ambiente

Crie um arquivo .env na raiz do projeto:
GEMINI_API=SUA_CHAVE_DE_API(pode ser qualquer chave de IA, só terá que configurar no core/config.py)

▶️ Como Rodar Localmente (Sem Docker)
1️⃣ Instalar o uv
pip install uv

2️⃣ Instalar dependências
uv sync

3️⃣ Rodar o servidor
fastapi dev main.py

Acesse:
http://localhost:8000/docs

🐳 Como Rodar com Docker

1️⃣ Build da imagem
docker build -t analyzer-api .

2️⃣ Executar container
docker run -p 8000:8000 analyzer-api

Acesse:
http://localhost:8000/docs

📡 Exemplo de Uso da API
Endpoint de Ranking

POST /api/v1/rank-candidates

Payload

{
  "job": {
    "title": "Desenvolvedor Backend Python",
    "description": "Atuar no desenvolvimento de APIs",
    "requirements": ["Python", "FastAPI", "SQL"]
  },
  "candidates": [
    {
      "type": "text",
      "content": "Currículo em texto..."
    },
    {
      "type": "pdf",
      "content": "BASE64_DO_PDF"
    }
  ]
}


Resposta:

[
  {
    "score": 88,
    "tech_analysis": "Alta aderência técnica",
    "hr_analysis": "Perfil compatível",
    "source_type": "text"
  }
]

