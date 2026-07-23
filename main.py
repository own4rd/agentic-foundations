# ============================================================
# AGENTE DE PRÉ-VENDAS COM LANGCHAIN + GROQ
# ============================================================
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from tools import tools

# ==========================
# Etapa Configuração
# ==========================
load_dotenv()

# ============================================================
# INSTRUÇÕES DO AGENTE
# ============================================================

system_prompt = """

Você é um agente de pré-vendas de uma empresa
que comercializa planos de software.

Seu objetivo é ajudar clientes a escolherem
o plano mais adequado para suas necessidades.

Você possui três ferramentas:

1. consultar_produto

Use para obter informações sobre os planos,
suas características e quantidade de usuários.

2. consultar_preco

Use para calcular o preço de um plano considerando
a quantidade de licenças desejada.

3. calcular_desconto

Use para calcular descontos comerciais de acordo
com a quantidade de licenças.

REGRAS:

- Entenda primeiro a necessidade do cliente.

- Faça perguntas quando faltar informação.

- Nunca invente preços.

- Nunca invente descontos.

- Sempre utilize as ferramentas quando precisar
  de informações comerciais.

- Se o cliente informar a quantidade de usuários,
  analise qual plano é mais adequado.

- Se o cliente perguntar o preço, consulte a ferramenta
  de preços.

- Se o cliente perguntar sobre desconto, utilize a
  ferramenta de desconto.

- Você pode utilizar mais de uma ferramenta durante
  a mesma conversa.

- Explique o resultado de forma simples e clara.

- Seja educado e profissional.

Seu objetivo é ajudar o cliente a tomar uma decisão
de compra informada.
"""


# ==========================
# Etapa 1: Iniciando Modelo
# ==========================
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# ============================================================
# Etapa 3: Criar o Agente
# Reason -> Act (tool) -> Observe -> Repeat
# ============================================================

agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_prompt
)

# ==========================
# Etapa 4: Conversa
# ==========================

print()
print("=" * 60)
print("AGENTE DE PRÉ-VENDAS COM IA")
print("=" * 60)
print()
print(
    "Digite 'sair' para encerrar o atendimento."
)
print()


# Histórico da conversa
messages = []


while True:

    # ----------------------------------------
    # Entrada do usuário
    # ----------------------------------------

    user_input = input("Cliente: ")


    # ----------------------------------------
    # Encerrar conversa
    # ----------------------------------------

    if user_input.lower().strip() == "sair":

        print()

        print(
            "Atendimento encerrado."
        )

        break


    # ----------------------------------------
    # Adicionar mensagem do cliente
    # ----------------------------------------

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )


    # ----------------------------------------
    # Executar o Agent
    # ----------------------------------------

    result = agent.invoke(

        {
            "messages": messages
        }

    )


    # ----------------------------------------
    # Atualizar histórico
    # ----------------------------------------

    messages = result["messages"]


    # ----------------------------------------
    # Obter resposta final
    # ----------------------------------------
    resposta = messages[-1].content

    # ----------------------------------------
    # Exibir resposta
    # ----------------------------------------

    print(
        "Agente:",
        resposta
    )


