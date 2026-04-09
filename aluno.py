"""
Módulo de gerenciamento de alunos
"""

alunos = []

def cadastrar_aluno():
    nome = input("Nome do aluno: ")
    ra = input("RA do aluno: ")
    aluno = {"nome": nome, "ra": ra}
    alunos.append(aluno)
    print(f"Aluno {nome} cadastrado com sucesso!")

def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    print("\n--- Lista de Alunos ---")
    for aluno in alunos:
        print(f"RA: {aluno['ra']} | Nome: {aluno['nome']}")
