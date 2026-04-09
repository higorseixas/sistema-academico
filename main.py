"""
Sistema Acadêmico - Módulo Principal
"""

from aluno import cadastrar_aluno, listar_alunos
from notas import registrar_nota, calcular_media

def menu():
    print("=" * 40)
    print("   SISTEMA ACADÊMICO")
    print("=" * 40)
    print("1. Cadastrar aluno")
    print("2. Listar alunos")
    print("3. Registrar nota")
    print("4. Calcular média")
    print("0. Sair")
    return input("Escolha uma opção: ")

def main():
    while True:
        opcao = menu()
        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            registrar_nota()
        elif opcao == "4":
            calcular_media()
        elif opcao == "0":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
