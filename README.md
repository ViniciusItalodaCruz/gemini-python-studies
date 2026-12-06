# Python AI Studies

Repositório dedicado ao estudo de Inteligência Artificial (IA), Large Language Models (LLMs), engenharia de prompts e integrações com modelos de IA generativa utilizando Python.

## Sobre o projeto

Este projeto é um ambiente de aprendizado e experimentação prática, com o objetivo de aprofundar conhecimentos em inteligência artificial, explorar diferentes modelos e desenvolver aplicações utilizando IA generativa.

## Tecnologias utilizadas

- Python
- Google Gemini API
- Google Gen AI SDK

## Objetivos de aprendizado

- Compreender o funcionamento dos Large Language Models (LLMs).
- Explorar técnicas de engenharia de prompts.
- Trabalhar com instruções de sistema e prompts de usuários.
- Integrar APIs de inteligência artificial utilizando Python.
- Experimentar diferentes modelos e configurações.
- Explorar agentes de IA, embeddings e Retrieval-Augmented Generation (RAG).

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/ViniciusItalodaCruz/python-ai-studies.git
cd python-ai-studies
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no macOS ou Linux:

```bash
source .venv/bin/activate
```

No Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
pip install google-genai
```

### 4. Configure a chave da API

Gere uma chave de acesso através do [Google AI Studio](https://aistudio.google.com/apikey).

No macOS ou Linux:

```bash
export GEMINI_API_KEY="sua-chave-api"
```

No Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="sua-chave-api"
```

**Importante:** nunca compartilhe ou versione chaves de API e outras credenciais sensíveis.

### 5. Execute a aplicação

```bash
python chat.py
```

## Roadmap

- [x] Integração com a API do Google Gemini
- [x] Interação através de prompts
- [x] Instruções de sistema (System Instructions)
- [ ] Histórico de conversas
- [ ] Respostas estruturadas (Structured Outputs)
- [ ] Respostas em tempo real (Streaming)
- [ ] Chamadas de funções (Function Calling)
- [ ] Integração com diferentes provedores de IA
- [ ] Embeddings
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Agentes de inteligência artificial
- [ ] Testes automatizados

## Referências

- [Documentação oficial do Python](https://docs.python.org/3/)
- [Documentação da API do Google Gemini](https://ai.google.dev/gemini-api/docs)
- [Google Gen AI SDK](https://github.com/googleapis/python-genai)

## Autor

Desenvolvido por [Vinicius Italo da Cruz](https://github.com/ViniciusItalodaCruz).

Este repositório faz parte de uma jornada contínua de aprendizado em inteligência artificial, engenharia de software e desenvolvimento com Python.
