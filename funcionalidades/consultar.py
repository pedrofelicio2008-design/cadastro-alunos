from dados import carregar_alunos

def consultar_aluno():
    alunos = carregar_alunos()
    print("\n--- CONSULTAR ALUNO ---")
    matricula = input("Digite a matrícula do aluno: ").strip()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Aluno encontrado!")
            print("Nome:", aluno["nome"])
            print("Matrícula:", aluno["matricula"])
            print("Curso:", aluno["curso"])
            return
    print("Aluno não encontrado.")
