# Introdução aos LLMs (Large Language Models)

## Descrição

Este projeto foi desenvolvido como parte do curso Formação em IA, oferecido pelo Instituto ECOA PUC-Rio em parceria com o Serratec, com foco na exploração prática de Large Language Models (LLMs).

A aplicação integra Python com a API da OpenAI para gerar automaticamente uma narrativa sobre a evolução da Inteligência Artificial até o surgimento dos LLMs. O projeto demonstra, na prática, como utilizar modelos de linguagem para geração de texto, explorando conceitos iniciais de IA generativa.

## Objetivo

Demonstrar como consumir APIs de modelos de linguagem e aplicar conceitos fundamentais de IA generativa no desenvolvimento de aplicações, servindo como base para projetos mais avançados com LLMs.

## Pré-requisitos

- Python 3.8 ou superior
- Conta na OpenAI ou OpenRouter para obter chaves de API

## Instalação

1. Clone ou baixe este repositório.
2. Instale as dependências:
   ```
   pip install -qU "langchain[openai]"
   pip install openai python-dotenv
   ```
3. Crie um arquivo `.env` na raiz do projeto e adicione suas chaves de API:
   ```
   OPENAI_API_KEY=your_openai_api_key
   OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
   ```

## Uso

Execute o script principal:

```
python api_openai.py
```

O script irá gerar e imprimir uma história sobre o desenvolvimento da IA.

## Dependências

- `openai`: Para interagir com a API da OpenAI.
- `python-dotenv`: Para carregar variáveis de ambiente do arquivo `.env`.

## Estrutura do Projeto

- `api_openai.py`: Script principal que configura o cliente OpenAI e faz uma chamada para gerar conteúdo.
