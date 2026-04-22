# def ler(nomeArquivo):
#     try:
#         with open(nomeArquivo, 'r', encoding='utf-8') as f:
#             conteudo = f.readlines()
#             return [linha.strip() for linha in conteudo]
#     except FileNotFoundError:
#         return ['Produto A : 123', "", 'Produto B', 'Produto C, 789 \n']
    
# dadosBrutos = ler('produtos.txt')
# print(f'conteudo do arquivo {dadosBrutos}')
# print(f'tipo de dados : {type(dadosBrutos[0])}')



# nomeCompleto = "   Marcos Paulo Simoes Leite Pereira         "

# nomeLimpo = nomeCompleto.strip()

# print(f'com espaçamento {nomeCompleto}')
# print(f'limpando os espaçamentos {nomeLimpo}')

# primeiraLetra = nomeLimpo[0]

# print(f'a primeira letra pos limpeza é {primeiraLetra}')

# primeroNome = nomeLimpo[:nomeLimpo.find(" ")]

# print(f'o primeiro nome é {primeroNome}')

# sobreNome = nomeLimpo[-7:]

# print(f'o sobrenome é {sobreNome}')
