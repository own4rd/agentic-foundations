# ============================================================
# TOOLS DO AGENTE DE PRÉ-VENDAS
# ============================================================
from langchain_core.tools import tool


# ------------------------------------------------------------
# TOOL 1: CONSULTAR PRODUTO
# ------------------------------------------------------------
@tool
def consultar_produto(produto: str) -> str:
    """
    Consulta informações sobre os produtos e planos
    disponíveis para venda.

    Use esta ferramenta quando o cliente perguntar sobre
    produtos, planos, características ou capacidade de usuários.

    O parâmetro produto pode ser:
    - "basico"
    - "profissional"
    - "empresarial"
    - "todos" quando o cliente quiser conhecer todos os planos.

    Args:
        produto: Nome do produto ou "todos" para consultar
                 todos os planos disponíveis.

    Returns:
        Informações sobre um ou todos os produtos.
    """

    produtos = {
        "basico": {
            "nome": "Plano Básico",
            "preco": 99,
            "usuarios": 3,
            "descricao": "Ideal para pequenos negócios."
        },
        "profissional": {
            "nome": "Plano Profissional",
            "preco": 499,
            "usuarios": 15,
            "descricao": "Ideal para empresas em crescimento."
        },
        "empresarial": {
            "nome": "Plano Empresarial",
            "preco": 999,
            "usuarios": 50,
            "descricao": "Ideal para empresas de médio porte."
        }
    }

    produto = produto.lower().strip()

    # Consulta todos os produtos
    if produto == "todos":

        resultado = []

        for chave, p in produtos.items():

            resultado.append(
                f"""
Produto: {p['nome']}
Preço mensal: R$ {p['preco']:.2f}
Usuários: até {p['usuarios']}
Descrição: {p['descricao']}
"""
            )

        return "\n".join(resultado)

    # Consulta produto específico
    if produto not in produtos:

        return (
            f"O produto '{produto}' não foi encontrado. "
            "Os produtos disponíveis são: "
            "basico, profissional e empresarial."
        )

    p = produtos[produto]

    return (
        f"Produto: {p['nome']}\n"
        f"Preço mensal: R$ {p['preco']:.2f}\n"
        f"Usuários: até {p['usuarios']}\n"
        f"Descrição: {p['descricao']}"
    )

# ------------------------------------------------------------
# TOOL 2: CONSULTAR PREÇO
# ------------------------------------------------------------

@tool
def consultar_preco(
    produto: str,
    quantidade: int | str = 1
) -> str:
    """
    Consulta o preço de um plano considerando a quantidade
    de licenças ou unidades solicitadas pelo cliente.

    Use esta ferramenta quando o cliente perguntar:
    - Quanto custa um produto
    - Qual o preço de um plano
    - Quanto custará comprar várias licenças
    - Qual o valor total de uma compra

    Args:
        produto: Nome do produto ou plano.
        quantidade: Quantidade de licenças ou unidades
                    desejadas pelo cliente.

    Returns:
        O preço unitário e o valor total da compra.
    """

    precos = {
        "basico": 99,
        "profissional": 499,
        "empresarial": 999

    }

    produto = produto.lower().strip()

    if produto not in precos:

        return (
            f"Não foi possível encontrar "
            f"o preço do produto '{produto}'."
        )

    preco = precos[produto]

    quantidade = int(quantidade)

    total = preco * quantidade

    return (
        f"Produto: {produto}\n"
        f"Preço unitário: R$ {preco:.2f}\n"
        f"Quantidade: {quantidade}\n"
        f"Total: R$ {total:.2f}"
    )


# ------------------------------------------------------------
# TOOL 3: CALCULAR DESCONTO
# ------------------------------------------------------------

@tool
def calcular_desconto(
    valor: float | str,
    quantidade: int | str
) -> str:
    """
    Calcula um desconto comercial com base no valor total
    da compra e na quantidade de licenças adquiridas.

    Regras comerciais:
    - Menos de 5 licenças: sem desconto
    - De 5 a 9 licenças: 5% de desconto
    - De 10 a 19 licenças: 10% de desconto
    - 20 ou mais licenças: 20% de desconto

    Use esta ferramenta quando o cliente:
    - Perguntar se existe desconto
    - Comprar várias licenças
    - Solicitar uma condição comercial

    Args:
        valor: Valor total da compra antes do desconto.
        quantidade: Quantidade de licenças ou unidades.

    Returns:
        Percentual de desconto, valor do desconto e
        valor final da compra.
    """

    valor = float(valor)
    quantidade = int(quantidade)

    if quantidade >= 20:

        percentual = 20

    elif quantidade >= 10:

        percentual = 10

    elif quantidade >= 5:

        percentual = 5

    else:

        percentual = 0


    desconto = valor * percentual / 100

    valor_final = valor - desconto


    return (
        f"Desconto aplicado: {percentual}%\n"
        f"Valor original: R$ {valor:.2f}\n"
        f"Valor do desconto: R$ {desconto:.2f}\n"
        f"Valor final: R$ {valor_final:.2f}"
    )


# ------------------------------------------------------------
# TOOL 4: CONSULTAR CLIENTE
# ------------------------------------------------------------

@tool
def consultar_cliente(nome: str) -> str:
    """
    Consulta informações de um cliente existente no CRM.

    Use esta ferramenta quando o cliente informar seu nome
    e você precisar verificar se ele já possui cadastro
    ou histórico de compras.

    Args:
        nome: Nome do cliente que será pesquisado no CRM.

    Returns:
        Informações do cliente, incluindo empresa,
        segmento e histórico da última compra.
    """

    clientes = {

        "joao": {

            "empresa": "Loja XYZ",

            "segmento": "Varejo",

            "ultima_compra": "Plano Básico",

            "meses_desde_compra": 3

        },

        "maria": {

            "empresa": "Empresa ABC",

            "segmento": "Tecnologia",

            "ultima_compra": "Plano Profissional",

            "meses_desde_compra": 1

        }

    }


    nome = nome.lower().strip()


    if nome not in clientes:

        return (
            f"O cliente '{nome}' "
            "não foi encontrado no CRM."
        )


    cliente = clientes[nome]


    return (

        f"Empresa: {cliente['empresa']}\n"

        f"Segmento: {cliente['segmento']}\n"

        f"Última compra: "
        f"{cliente['ultima_compra']}\n"

        f"Meses desde a última compra: "
        f"{cliente['meses_desde_compra']}"

    )


tools = [
    consultar_produto,
    consultar_preco,
    calcular_desconto,
]
