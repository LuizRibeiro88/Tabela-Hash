class NodoEstado:
    def __init__(self, sigla, nome_estado):
        self.sigla = sigla
        self.nome_estado = nome_estado
        self.proximo = None

class TabelaHash:
    def __init__(self):
        self.tabela = [None] * 10  # 10 posições na tabela

    def funcao_hash(self, sigla):
        """Calcula a posição usando a regra especificada"""
        if sigla == "DF":
            return 7  # Regra para DF
        char1_ascii = ord(sigla[0])
        char2_ascii = ord(sigla[1])
        return (char1_ascii + char2_ascii) % 10

    def inserir(self, sigla, nome_estado):
        """Insere um novo estado na tabela (no início da lista)"""
        posicao = self.funcao_hash(sigla)
        novo_nodo = NodoEstado(sigla, nome_estado)
        novo_nodo.proximo = self.tabela[posicao]
        self.tabela[posicao] = novo_nodo

    def imprimir(self):
        """Imprime a tabela hash com todos os estados em cada posição"""
        for i, head in enumerate(self.tabela):
            print(f"Posição {i}: ", end="")
            atual = head
            while atual:
                print(f"{atual.sigla} ", end="")
                atual = atual.proximo
            print()

    def buscar(self, sigla):
        """Busca um estado pelo sigla e retorna o nome e a posição na tabela"""
        posicao = self.funcao_hash(sigla)
        atual = self.tabela[posicao]
        while atual:
            if atual.sigla == sigla:
                return atual.nome_estado, posicao  # Encontrou
            atual = atual.proximo
        return None, posicao  # Não encontrou, mas mostra posição calculada

# Lista de estados
estados = [
    ("AC", "Acre"), ("AL", "Alagoas"), ("AP", "Amapá"), ("AM", "Amazonas"),
    ("BA", "Bahia"), ("CE", "Ceará"), ("ES", "Espírito Santo"), ("GO", "Goiás"),
    ("MA", "Maranhão"), ("MT", "Mato Grosso"), ("MS", "Mato Grosso do Sul"),
    ("MG", "Minas Gerais"), ("PA", "Pará"), ("PB", "Paraíba"), ("PR", "Paraná"),
    ("PE", "Pernambuco"), ("PI", "Piauí"), ("RJ", "Rio de Janeiro"),
    ("RN", "Rio Grande do Norte"), ("RS", "Rio Grande do Sul"),
    ("RO", "Rondônia"), ("RR", "Roraima"), ("SC", "Santa Catarina"),
    ("SP", "São Paulo"), ("SE", "Sergipe"), ("TO", "Tocantins"),
    ("DF", "Distrito Federal")
]

# Criar tabela hash
tabela_hash = TabelaHash()

# Inserir estados
for sigla, nome in estados:
    tabela_hash.inserir(sigla, nome)

# Inserir estado fictício
tabela_hash.inserir("LR", "Luiz Ribeiro")

# Imprimir tabela
print(">>> Tabela Hash:")
tabela_hash.imprimir()

# Buscar estados
print("\n>>> Buscas:")
buscas = ["SP", "RJ", "LR", "DF", "DE"]
for sigla in buscas:
    resultado, pos = tabela_hash.buscar(sigla)
    if resultado:
        print(f"{sigla} encontrado: {resultado} na posição {pos}")
    else:
        print(f"{sigla} não encontrado (posição calculada: {pos})")
