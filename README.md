# Langchain (Aula 2o periodo CESMAC)

## Objetivo da aula

Apresentar os conceitos fundamentais de agentes de IA usando LangChain,
demonstrando na prática como construir um agente capaz de raciocinar,
decidir quando usar ferramentas (tools) e executar ações para responder
às necessidades de um cliente, seguindo o ciclo Reason -> Act -> Observe.

O exemplo utilizado é um agente de pré-vendas que ajuda clientes a
escolherem o plano de software mais adequado, consultando produtos,
calculando preços e aplicando descontos comerciais.

## Estrutura do projeto

- `main.py`: configuração do modelo, do agente e o loop de conversa no
  terminal.
- `tools.py`: definição das ferramentas (tools) que o agente pode usar:
  `consultar_produto`, `consultar_preco`, `calcular_desconto` e
  `consultar_cliente`.
- `.env.example`: exemplo de variáveis de ambiente necessárias.

## Pré-requisitos

- Python 3.12+
- Uma chave de API da Groq (https://console.groq.com)

## Instalação

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuração

Copie o arquivo de exemplo e preencha com sua chave da Groq:

```bash
cp .env.example .env
```

Edite o `.env` e informe:

```
GROQ_API_KEY=sua-chave-da-groq
```

## Executando

```bash
python3 main.py
```

Digite mensagens simulando um cliente interessado nos planos. Para
encerrar o atendimento, digite `sair`.

## Modelo utilizado

O agente usa o modelo `llama-3.3-70b-versatile` via Groq, com
`temperature=0` para respostas mais previsíveis e consistentes.
