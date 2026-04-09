"""
Sistema Acadêmico - Módulo Principal
Versão 2.0 - Com relatório de desempenho
"""

from aluno import cadastrar_aluno, listar_alunos
from notas import registrar_nota, calcular_media, gerar_relatorio

def menu():
    print("=" * 40)
    print("   SISTEMA ACADÊMICO v2.0")
    print("=" * 40)
    print("1. Cadastrar aluno")
    print("2. Listar alunos")
    print("3. Registrar nota")
    print("4. Calcular média")
    print("5. Gerar relatório de desempenho")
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
        elif opcao == "5":
            gerar_relatorio()
        elif opcao == "0":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
