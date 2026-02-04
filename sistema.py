import json #essa biblioteca me permite salvar os arquivos

def cadastrar_aluno(alunos, nome, idade, curso):
        alunos.append({
            "nome": nome,
            "idade": idade,
            "curso": curso,
            "notas": [],
            "media": 0,
            "aprovado": False
        })
        print(f"aluno de nome '{nome}', com idade '{idade}' no curso '{curso}' foi cadastrado com sucesso \n")

def listar_alunos(alunos):
        print("\n sua lista de alunos cadastrados: \n")

        if not alunos:
            return
        for indice, aluno in enumerate(alunos, start=1):
            status = "APROVADO" if aluno["aprovado"] else " "
            nome_aluno = aluno["nome"]
            idade_aluno = aluno["idade"]
            curso_aluno = aluno["curso"]
            media_aluno = aluno["media"]

            print(f"{indice}. [{status}] {nome_aluno} / {curso_aluno}/ {idade_aluno} / Média {media_aluno}")

def adicionar_nota(alunos):
        listar_alunos(alunos)
        indice = input("digite o numero do aluno que voce quer adicionar nota: ")
        indice_ajustado = int(indice) - 1

        if 0 <= indice_ajustado < len(alunos):
            aluno = alunos[indice_ajustado]

            qtd = int(input("quantas notas voce quer adicionar? "))

            for i in range(qtd):
                nota = float(input(f"digite a {i+1} nota "))
                aluno["notas"].append(nota)

            escolha_adicionar_nota = int(input("voce deseja calcular a média das notas? 1-sim / 2- não : "))
            if escolha_adicionar_nota == 1:
                total_notas = sum(aluno["notas"])
                qtd_notas = len(aluno["notas"])
                media = total_notas / qtd_notas
                
                aluno["media"] = media
                
                print(f"\na media do aluno é de {media}")
            else:
                print("\nvoce escolheu não, voltando ao menu normal\n")
                return
            
def ver_medias(alunos):
    listar_alunos(alunos)
    indice = input("qual é o aluno que voce deseja calcular a media? ")
    indice_ajustado = int(indice) - 1
    
    

    if 0 <= indice_ajustado < len(alunos):
        aluno = alunos[indice_ajustado]

        if not aluno["notas"]:
             print(f"o aluno {aluno['nome']} não tem notas cadastradas")
             print("volte na opção 3 para adicionar as notas para os alunos")
             return
        
        total_notas = sum(aluno['notas'])
        qtd_notas = len(aluno['notas'])
        media = total_notas / qtd_notas

        aluno["media"] = media

        if media >= 6:
             aluno["aprovado"] = True
        else:
             aluno["aprovado"] = False

        print(f"\n --| Media do aluno {aluno['nome']} --| \n")
        print(f"notas lançadas: {aluno['notas']} ")
        print(f" a media final do aluno foi de: {media:.2f}")

        situacao = "APROVADO" if aluno["aprovado"] else "REPROVADO"
        print(f"situação do aluno: {situacao}")
    else:
         print("aluno não encontrado")

def buscar_alunos(alunos):
    busca = input("digite o nome do aluno: ")

    encontrou = False
    print(f"resultados pra {busca}")
    for aluno in alunos:
        if busca.lower() in aluno["nome"].lower():
            if aluno["notas"]:
                 txt_media = f"{aluno['media']:.2f}"
            else:
                 txt_media = "Média Não calculada"


            situacao = "APROVADO" if aluno["aprovado"] else " "
            print(f"[{situacao}] {aluno['nome']} / {aluno['curso']} / {aluno['idade']} / {txt_media} ")
            print(f"notas do aluno: {aluno['notas']}")
            print("-" * 30) #so pra um espaco aqui
            encontrou = True
    if not encontrou:
         print("nenhum nome encontrado no momento")

def remover_alunos(alunos):
     listar_alunos(alunos)

     indice = input("digite o numero do aluno que voce quer remover: ")
     indice_ajustado = int(indice) - 1

     if 0 <= indice_ajustado < len(alunos):
          removido = alunos.pop(indice_ajustado)
          print(f"o aluno {removido['nome']} foi removido com sucesso")
     else:
          print("indice invalido, tente novamente")
          return

def salvar_dados(alunos):
    nome_arquivo = "alunos_data.json"

    try:
          with open(nome_arquivo, "w") as arquivo: # w de escrever arquivo
               json.dump(alunos, arquivo, indent=4) #o ident deixa o arquivo bom de ler
               print(f"\n seus arquivos foram salvos no '{nome_arquivo}'")
    except Exception as erro:
          print(f"ocorreu um erro: {erro}")

def carregar_dados():
    nome_arquivo = "alunos_data.json"

    try:
          
          with open(nome_arquivo, "r") as arquivo:
               dados = json.load(arquivo)
               print(f"dados carregados, {len(dados)} alunos encontrados")
               return dados
    except FileNotFoundError:
          return [] #retorna lista vazia caso n haja arquivo
    except Exception as erro:
          print(f"erro ao carregar: {erro}")
          return []

alunos = carregar_dados()

while True:
        print("\nescolha uma opção:\n")

        print("1- Cadastrar Aluno")
        print("2- Listar alunos")
        print("3- Adicionar Notas ")
        print("4- Ver médias")
        print("5- buscar aluno")
        print("6- remover aluno")
        print("7- salvar dados")
        print("8- carregar dados")
        print("9- sair")

        escolha = input("\nescolha uma opção: \n")

        if escolha == "1":
            nome = input("digite o nome do aluno: ")
            idade = input("digite a idade do aluno: ")
            curso = input("digite o curso do aluno: ")
            cadastrar_aluno(alunos, nome, idade, curso)

        elif escolha == "2":
            listar_alunos(alunos)

        elif escolha == "3":
             adicionar_nota(alunos)

        elif escolha == "4":
             ver_medias(alunos)
        
        elif escolha == "5":
             buscar_alunos(alunos)

        elif escolha == "6":
             remover_alunos(alunos)
        elif escolha == "7":
             salvar_dados(alunos)
        
        elif escolha == "8":
             alunos = carregar_dados()

        
        
        elif escolha == "9":
            salvar_dados(alunos)
            print("\nvoce escolheu sair\n")
            break