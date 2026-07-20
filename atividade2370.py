# abaixo está o código da atividade 2370, precisei de ajuda, chat corrigiu usando map e split !
def formar_times():
    N, T = map(int, input("Digite N e T: ").split())

    alunos = []

    for _ in range(N):
        nome, habilidade = input("Digite o nome e a habilidade: ").split()
        habilidade = int(habilidade)
        alunos.append((habilidade, nome))

    alunos.sort(reverse=True)

    times = [[] for _ in range(T)]

    for indice, (_, nome) in enumerate(alunos):
        numero_time = indice % T
        times[numero_time].append(nome)

    print("\n===== TIMES FORMADOS =====\n")

    for indice in range(T):
        times[indice].sort()

        print(f"Time {indice + 1}")

        for nome in times[indice]:
            print(nome)

        print()


while True:
    print("========== MENU ==========")
    print("1 - Formar times")
    print("2 - Sair")
    print("==========================")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        formar_times()

    elif opcao == "2":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida. Tente novamente.\n")


