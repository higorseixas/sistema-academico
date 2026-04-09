"""
Módulo de gerenciamento de notas
"""

notas = {}

def registrar_nota():
    ra = input("RA do aluno: ")
    nota = float(input("Nota: "))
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
