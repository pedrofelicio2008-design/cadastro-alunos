from dados import carregar_alunos, salvar_alunos

def excluir_aluno():
    alunos = carregar_alunos()
    print("\n--- EXCLUIR ALUNO ---")
    matricula = input("Digite a matrícula do aluno que deseja excluir: ").strip()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            alunos.remove(aluno)
            salvar_alunos(alunos)
            print("Aluno excluído com sucesso!")
            return
    print("Aluno não encontrado.")
