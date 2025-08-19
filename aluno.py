# Dicionário para armazenar os dados dos alunos
# A chave será o nome do aluno e o valor será outro dicionário com 'idade' e 'notas'
alunos = {}

def adicionar_aluno():
    """Adiciona um novo aluno ao dicionário."""
    nome = input("Digite o nome do aluno: ").strip().title()
    if nome in alunos:
        print(f"Erro: O aluno '{nome}' já existe.")
        return

    try:
        idade = int(input(f"Digite a idade de {nome}: "))
        notas_str = input(f"Digite as notas de {nome} (separadas por vírgula): ")
        notas = [float(nota.strip()) for nota in notas_str.split(',')]
        
        alunos[nome] = {'idade': idade, 'notas': notas}
        print(f"Aluno '{nome}' adicionado com sucesso!")
    except ValueError:
        print("Erro: Idade e notas devem ser números. Tente novamente.")

def visualizar_alunos():
    """Exibe todos os alunos e seus dados."""
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    print("\n--- Lista de Alunos ---")
    for nome, dados in alunos.items():
        print(f"Nome: {nome}")
        print(f"Idade: {dados['idade']} anos")
        print(f"Notas: {dados['notas']}")
        print(f"Média: {sum(dados['notas']) / len(dados['notas']):.2f}")
        print("-" * 20)

def buscar_aluno():
    """Busca e exibe os dados de um aluno específico."""
    nome = input("Digite o nome do aluno que deseja buscar: ").strip().title()
    
    if nome in alunos:
        dados = alunos[nome]
        print(f"\n--- Dados de {nome} ---")
        print(f"Nome: {nome}")
        print(f"Idade: {dados['idade']} anos")
        print(f"Notas: {dados['notas']}")
        print(f"Média: {sum(dados['notas']) / len(dados['notas']):.2f}")
    else:
        print(f"Aluno '{nome}' não encontrado.")

def menu():
    """Exibe o menu de opções e controla o fluxo do programa."""
    while True:
        print("\n--- Sistema de Gestão de Alunos ---")
        print("1. Adicionar aluno")
        print("2. Visualizar todos os alunos")
        print("3. Buscar aluno")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            adicionar_aluno()
        elif opcao == '2':
            visualizar_alunos()
        elif opcao == '3':
            buscar_aluno()
        elif opcao == '4':
            print("Saindo do programa. Até mais!")
            break
        else:
            print("Opção inválida. Por favor, escolha um número de 1 a 4.")

# Inicia o programa
if __name__ == "__main__":
    menu()