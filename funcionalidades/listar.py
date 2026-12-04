from dados import carregar_alunos

def listar_alunos():
    alunos = carregar_alunos()
    print("\n--- ALUNOS CADASTRADOS ---")
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return
    for aluno in alunos:
        print("-------------------------")
        print("Nome:", aluno["nome"])
        print("Matrícula:", aluno["matricula"])
        print("Curso:", aluno["curso"])
