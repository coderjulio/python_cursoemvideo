# def atualizar_dados_pessoa(lista_pessoas, nome, novos_dados):
#     """
#     Atualiza os dados de uma pessoa na lista de dicionários.

#     Parâmetros:
#     - lista_pessoas: Lista de dicionários representando pessoas.
#     - nome: Nome da pessoa cujos dados devem ser atualizados.
#     - novos_dados: Dicionário contendo os novos dados a serem atualizados.

#     Retorna True se a pessoa foi encontrada e os dados foram atualizados, False caso contrário.
#     """
#     for pessoa in lista_pessoas:
#         if pessoa['nome'] == nome:
#             pessoa.update(novos_dados)
#             return True
#     return False

# # Exemplo de uso:
dados = [
    {'nome': 'Alice', 'idade': 25, 'cidade': 'São Paulo'},
    {'nome': 'Bob', 'idade': 30, 'cidade': 'Rio de Janeiro'},
    {'nome': 'Charlie', 'idade': 22, 'cidade': 'Belo Horizonte'}
]

def atualizar_funcionario(nome=None, idade=None, cidade=None):
        if nome is not None:
            dados['nome'] = str(nome)
        if idade is not None:
            dados['idade'] = idade
        if cidade is not None:
            dados['cidade'] = str(cidade)
            print(f"Informações do funcionário {id} atualizadas com sucesso.")
        else:
            print(f"Funcionário com ID {id} não encontrado.")




print(dados)

# atualizar = str(input("Qual pessoa deseja atualizar? ")).capitalize()
# nome_a_atualizar = atualizar
# idade = int(input("Qual a nova idade? "))
# cidade = str(input("Qual a nova cidade? "))
# novos_dados = {'idade': idade, 'cidade': cidade}

# if atualizar_dados_pessoa(lista_de_pessoas, nome_a_atualizar, novos_dados):
#     print(f'Dados de {nome_a_atualizar} atualizados:')
#     print(lista_de_pessoas)
# else:
#     print(f'{nome_a_atualizar} não encontrado na lista.')