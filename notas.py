"""
Módulo de gerenciamento de notas
Atualização: validação de entrada
"""

notas = {}

def registrar_nota():
    ra = input("RA do aluno: ")
    try:
        nota = float(input("Nota (0 a 10): "))
        if nota < 0 or nota > 10:
            print("Erro: a nota deve estar entre 0 e 10.")
            return
    except ValueError:
        print("Erro: valor inválido para nota.")
        return
    if ra not in notas:
        notas[ra] = []
    notas[ra].append(nota)
    print(f"Nota {nota} registrada para o aluno RA {ra}.")

def calcular_media():
    ra = input("RA do aluno: ")
    if ra not in notas or len(notas[ra]) == 0:
        print("Nenhuma nota encontrada para este aluno.")
        return
    media = sum(notas[ra]) / len(notas[ra])
    print(f"Média do aluno RA {ra}: {media:.2f}")
