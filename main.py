from funcionalidades.cadastrar import cadastrar_aluno
from funcionalidades.listar import listar_alunos
from funcionalidades.consultar import consultar_aluno
from funcionalidades.excluir import excluir_aluno

def menu():
    while True:
        print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Consultar aluno")
        print("4 - Excluir aluno")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            consultar_aluno()
        elif opcao == "4":
            excluir_aluno()
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
