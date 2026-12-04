from dados import carregar_alunos, salvar_alunos

def cadastrar_aluno():
    alunos = carregar_alunos()
    print("\n--- CADASTRAR ALUNO ---")
    nome = input("Nome do aluno: ").strip()
    matricula = input("Matrícula: ").strip()
    curso = input("Curso: ").strip()

    if nome == "" or matricula == "" or curso == "":
        print("Todos os campos devem ser preenchidos.")
        return

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Já existe um aluno com essa matrícula.")
            return

    aluno = {"nome": nome, "matricula": matricula, "curso": curso}
    alunos.append(aluno)
    salvar_alunos(alunos)
    print("Aluno cadastrado com sucesso!")
