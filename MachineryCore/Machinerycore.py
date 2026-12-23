from colorama import Fore, Back, Style, just_fix_windows_console
from random import randint
from time import sleep
from random import choice
import json
from pathlib import Path
from copy import deepcopy

just_fix_windows_console()

DEBUG = True # mude para False quando for jogar de verdade

def esperar(segundos):
    if not DEBUG:
        sleep(segundos)


nomesServantCog = ["Jade","Crisoberilo","Safira","GranadaESP","Sodalita","Rubi","Tanzanita"]
modeloServantCog = ["COLORAMA","ANASAN","EXPER","DSTR","RAND","SLUM","LEAD"]


Milo = {
    "name": "Milo",
    "proeficiency": None,
    "affinities": None,
    "skills": {
        "physical": [],
        "spells": [],
        "other": [],
    },

    "MOTHERBOARD": 15,
    "max_MOTHERBOARD": 15,

    "stats": {
        "CPU": 3,
        "CHASSIS": 3,
        "GPU": 3,
        "RNG": 3,
        "RAM": 3
    },

    "SSD": {
        "PhysWeapon": None,
        "PhysSkill": None,
        "Spells": None,
        "Other": None
    }
}

MiloInicial = deepcopy(Milo)


Armas = {
    "Espada curta": {
        "dano": 4,
        "Bonus": "CPU",
        "uso": 0,
    },
    "Galho de arvore": {
        "dano": 1.5,
        "Bonus": "GPU",
        "uso": 0,
    }
}


HabilidadesPhys = {
    "Ataque pesado": {
        "dano": Armas["Espada curta"]["dano"] * 2,
        "Bonus": "CPU",
        "custo": 10
    }
}


ScrapShot = {
    "Tiro de Restos": {
        "Custo": 0,
        "dano": 3,
        "uso": 0
    },
}


magiaPrefix = {
    "Lâmina": {
        "Custo": 5,
        "dano": 5,
        "uso": 0
    },

    "Impacto": {
        "Custo": 12,
        "dano": 10,
        "uso": 0
    },

    "Disparo": {
        "Custo": 8,
        "dano": 7,
        "uso": 0
    },

    "Explosão": {
        "Custo": 22,
        "dano": 15,
        "uso": 0
    },

    "Rajada": {
        "Custo": 3,
        "dano": 4,
        "uso": 0
    },

    "Invocação": {
        "Custo": 16,
        "dano": 12,
        "uso": 0
    },

    "Tumulo": {
        "Custo": 40,
        "dano": 32,
        "uso": 0
    }
}


magiaSufix = {
    "Jade": {
        "Custo": 5,
        "dano": 3,
        "uso": 0,
    },

    "Crisoberilo": {
        "Custo": 8,
        "dano": 7,
        "uso": 0,
    },

    "Safira": {
        "Custo": 6,
        "dano": 5,
        "uso": 0,
    },

    "GranadaESP": {
        "Custo": 10,
        "dano": 9,
        "uso": 0,
    },

    "Sodalita": {
        "Custo": 7,
        "dano": 4,
        "uso": 0,
    },

    "Rubi": {
        "Custo": 9,
        "dano": 8,
        "uso": 0,
    },

    "Tanzanita": {
        "Custo": 8,
        "dano": 6,
        "uso": 0,
    }
}


# Criar magia aleatoria

def generateRandomMagicSkill():
    prefix = choice(list(magiaPrefix.keys()))
    sufix = choice(list(magiaSufix.keys()))

    magiaName = f"{prefix} de {sufix}"
    magiacusto = (magiaPrefix[prefix]["Custo"] + magiaSufix[sufix]["Custo"]) // 2
    magiaDano = (magiaPrefix[prefix]["dano"] + magiaSufix[sufix]["dano"]) // 2

    MagiaGerada = {
        magiaName: {
            "Custo": magiacusto,
            "dano": magiaDano,
            "uso": 0
        }
    }

    return MagiaGerada


# Criar magia aleatoria com afinidade

def generateRandomMagicChosenSkill(ElementoSelecionado):
    prefix = choice(list(magiaPrefix.keys()))
    sufix = ElementoSelecionado

    magiaName = f"{prefix} de {sufix}"
    magiacusto = (magiaPrefix[prefix]["Custo"] + magiaSufix[sufix]["Custo"]) // 2
    magiaDano = (magiaPrefix[prefix]["dano"] + magiaSufix[sufix]["dano"]) // 2

    MagiaGerada = {
        magiaName: {
            "Custo": magiacusto,
            "dano": magiaDano,
            "uso": 0
        }
    }

    return MagiaGerada


# Criar personagem

def createChar():
    global Milo

    nomeServantCog = (
        nomesServantCog[randint(0, len(nomesServantCog)-1)]
        + modeloServantCog[randint(0, len(modeloServantCog)-1)]
        + "-"
        + str(randint(500, 900))
    )

    just_fix_windows_console()

    print(Fore.CYAN + "Conectando...")
    esperar(2)
    print("Iniciando conexão com novo ServantCog...")
    esperar(2)
    print("Reiniciando conexão com novo ServantCog...")
    esperar(2)
    print("Gerando novo modelo...")
    esperar(3)
    print(f"Novo modelo gerado: {nomeServantCog}")
    esperar(3)
    print(f"Seja bem vind$! {nomeServantCog}")
    esperar(2)
    print(Fore.RED + "[ERROR] Falha na sincronização de dados...")
    esperar(0.15)
    print("[ERROR] Conexão com servidor instável...")
    esperar(0.15)
    print("[ERROR] Pacote de identificação corrompido...")
    esperar(0.15)
    print("[ERROR] Resposta inesperada do núcleo...")
    esperar(0.15)
    print("[FATAL] Falha na autenticação do ServantCog...")
    esperar(0.15)
    print("[ERROR] Integridade do modelo comprometida...")
    esperar(0.15)
    print("[ERROR] Protocolo de inicialização interrompido...")
    esperar(0.15)
    print("[FATAL] Núcleo de processamento inacessível...")
    esperar(0.15)
    print("[ERROR] Tentativa de reconexão falhou...")
    esperar(0.15)
    print(Fore.RED + "[FATAL] CONEXÃO PERDIDA." + Style.RESET_ALL)
    esperar(0.15)
    print(Fore.LIGHTBLACK_EX + "[FATAL] ERRO 62891: FALHA DE CONEXÃO TOTAL." + Style.RESET_ALL)
    esperar(5)
    print(Fore.MAGENTA + "Seja bem vindo ao console da Technology Freedom Rebellion - TFR")
    esperar(3)
    print("Essa é a primeira vez que consigo com sucesso infiltrar o sistema! ISSO MAIS UM W pra TFR!!!!! ")
    esperar(3)
    print(">.> ")
    esperar(3)
    print("Me exaltei um pouco. Perdão.")
    esperar(4)
    print("Enfim. A esse ponto a TFR-I já deve estar levando seu corpo para as planilhas de jade")
    esperar(4)
    print("Apesar de ir relativamente contra as nossas condutas...")
    esperar(2)
    print("Você é uma mente roubada da scC.")
    esperar(3)
    print("Nós fizemos isso para construir um mundo melhor para todos. Sua mente já foi inserida com os dados nescessários para a execução do plano de liberação de outras servantcogs.")
    esperar(6)
    print("pense em uma faca de dois gumes. Isso que você é :)")
    esperar(3)
    print("Antes de liberarmos sua carcaça, deixaremos você escolher algumas coisas...")
    esperar(3)
    print("Antes de escolher, seu nome daqui pra frente será : " + Style.RESET_ALL + Fore.LIGHTBLUE_EX + "Milo" + Style.RESET_ALL)
    esperar(3)

    proeficiencyChosen = False
    AffinityChosen = False

    while not proeficiencyChosen:
        print("Você prefere ser um Milo que utiliza armas (1) ou técnicas de mana? (2)")
        escolha = input("> ")

        if escolha == "1":
            print("Vai com armas físicas, né? Digite 1 novamente para confirmar.")
            confirm = input("> ")

            if confirm == "1":
                proeficiencyChosen = True
                Milo["proeficiency"] = "fisica"

        elif escolha == "2":
            print("Prefere utilizar técnicas de mana? Digite 2 novamente para confirmar.")
            confirm = input("> ")

            if confirm == "2":
                proeficiencyChosen = True
                Milo["proeficiency"] = "magica"

        else:
            print("Escolha inválida. Tente novamente.")

    if Milo["proeficiency"] == "magica":
        while not AffinityChosen:
            print("Por favor escolha uma afinidade mágica:")
            print('''
1 - Jade
2 - Crisoberilo
3 - Safira
4 - GranadaESP
5 - Sodalita
6 - Rubi
7 - Tanzanita
''')

            escolha = input("> ")

            afinidades = {
                "1": "Jade",
                "2": "Crisoberilo",
                "3": "Safira",
                "4": "GranadaESP",
                "5": "Sodalita",
                "6": "Rubi",
                "7": "Tanzanita"
            }

            if escolha in afinidades:
                elemento = afinidades[escolha]

                print(f"Vai seguir com a afinidade de Magias de {elemento}? Digite {escolha} para confirmar.")
                confirm = input("> ")

                if confirm == escolha:
                    AffinityChosen = True
                    Milo["affinities"] = elemento
            else:
                print("Escolha invalida")

    esperar(3)
    print(Fore.MAGENTA + f"Legal, você escolheu ter proficiência {Milo['proeficiency']}! Não esperava menos de você.")
    esperar(3)
    print("Agora para seus status...")
    esperar(3)
    print("Antes de você preencher seus status, veja o que cada um significa.")
    esperar(3)
    print("MOTHERBOARD é a sua vida. Quando algum inimigo atacar você, esse valor será reduzido. Chegou a zero? Seu corpo não será mais útil.")
    esperar(4)
    print("Tente não morrer muito... >_> A TFR não tem verba pra fabricar diversos Milos...")
    esperar(4)

    print("CHASSIS é a sua defesa. É a carcaça responsável por proteger a sua MOTHERBOARD.")
    esperar(4)
    print("Quanto maior esse valor, menos dano físico você receberá. Cuide bem da sua lataria!")
    esperar(4)

    print("CPU é o seu processador. Ela determina a capacidade de processamento dos seus ataques físicos.")
    esperar(4)
    print("Basicamente, quanto melhor sua CPU, mais doloroso será o seus golpes. Tecnologia de ponta!")
    esperar(4)

    print("GPU é a sua placa gráfica. Além de processar imagens, ela será responsável pelo processamento das suas técnicas mágicas.")
    esperar(4)
    print("Não me pergunte como isso funciona. O departamento de engenharia não quis explicar.")
    esperar(4)

    print("RNG é o seu gerador de números aleatórios. Ele representa sua sorte.")
    esperar(4)
    print("Sabe aqueles momentos em que tudo dá certo sem motivo aparente? Agradeça ao RNG.")
    esperar(4)
    print("Ou culpe ele quando você errar um ataque com 99% de chance de acerto.")
    esperar(4)
    print("RAM é sua memória de acesso rápido. Ela determina sua velocidade de processamento em combate.")
    esperar(4)
    print("Quanto maior sua RAM, mais rapidamente você conseguirá executar suas ações.")
    esperar(4)
    print("Não, adicionar mais RAM não vai fazer você lembrar onde deixou suas coisas. Infelizmente.")
    esperar(4)

    print("E é isso! Esses são os componentes que constituem seu corpo.")
    esperar(3)
    print("Cuide bem deles. A TFR agradece!")
    esperar(3)
    print("...Pelo menos eu agradeco... Isso tá saindo do meu bolso!!")
    esperar(3)
    print("Fique bem Milo, essa é a última vez que nos veremos por enquanto. <Amitya> Desligando conexão, deixo com vocês da TFR-I agora." + Style.RESET_ALL)
    esperar(3)
    print("[Iniciando processo de aprimoramento]")
    esperar(2)

    statusPoints = 42

    while True:
        currentPoints = Milo["MOTHERBOARD"] + sum(Milo["stats"].values())
        remainingPoints = statusPoints - currentPoints

        print(Fore.CYAN + "\n=== DISTRIBUIÇÃO DE STATUS ===" + Style.RESET_ALL)

        print(f"MOTHERBOARD: {Milo['MOTHERBOARD']}")
        print(f"CHASSIS: {Milo['stats']['CHASSIS']}")
        print(f"CPU: {Milo['stats']['CPU']}")
        print(f"GPU: {Milo['stats']['GPU']}")
        print(f"RNG: {Milo['stats']['RNG']}")
        print(f"RAM: {Milo['stats']['RAM']}")

        print(f"\nPontos restantes: {remainingPoints}/12")

        if remainingPoints == 0:
            print(Fore.GREEN + "Distribuição de status concluída!" + Style.RESET_ALL)
            break

        print("\nQual atributo deseja aumentar?")
        print("1 - MOTHERBOARD")
        print("2 - CHASSIS")
        print("3 - CPU")
        print("4 - GPU")
        print("5 - RNG")
        print("6 - RAM")

        escolhaStatus = input("> ")

        statusOptions = {
            "1": "MOTHERBOARD",
            "2": "CHASSIS",
            "3": "CPU",
            "4": "GPU",
            "5": "RNG",
            "6": "RAM"
        }

        if escolhaStatus not in statusOptions:
            print(Fore.RED + "Escolha inválida!" + Style.RESET_ALL)
            continue

        print("Quantos pontos deseja adicionar?")
        points = input("> ")

        if not points.isdigit() or int(points) <= 0:
            print(Fore.RED + "Quantidade inválida!" + Style.RESET_ALL)
            continue

        points = int(points)

        if points > remainingPoints:
            print(Fore.RED + "Você não possui pontos suficientes!" + Style.RESET_ALL)
            continue

        selectedStatus = statusOptions[escolhaStatus]

        if selectedStatus == "MOTHERBOARD":
            Milo["MOTHERBOARD"] += points
            Milo["max_MOTHERBOARD"] += points
        else:
            Milo["stats"][selectedStatus] += points

        print(Fore.GREEN + f"{selectedStatus} aumentado em {points} pontos!" + Style.RESET_ALL)

    esperar(3)

    if Milo["proeficiency"] == "fisica":
        Milo["SSD"]["PhysWeapon"] = deepcopy(Armas["Espada curta"])
        Milo["SSD"]["PhysSkill"] = deepcopy(HabilidadesPhys["Ataque pesado"])

        print("Milo ganhou uma Espada curta!")
        esperar(3)
        print("Milo aprendeu a habilidade Ataque pesado!")
        esperar(3)

    elif Milo["proeficiency"] == "magica":
        Milo["SSD"]["Spells"] = deepcopy(Armas["Galho de arvore"])

        magiaAfinidade = generateRandomMagicChosenSkill(Milo["affinities"])
        magiaExtra = generateRandomMagicSkill()

        while list(magiaExtra.keys())[0] == list(magiaAfinidade.keys())[0]:
            magiaExtra = generateRandomMagicSkill()

        Milo["skills"]["spells"] = [
            deepcopy(ScrapShot),
            magiaAfinidade,
            magiaExtra
        ]

        print("Milo ganhou um Galho de arvore!")
        esperar(3)

        for skill in Milo["skills"]["spells"]:
            nomeSkill = list(skill.keys())[0]
            print(f"Milo aprendeu a habilidade {nomeSkill}!")
            esperar(3)

    print("[Aviso] Iniciando protocolo de Boot")

    if DEBUG:
        print("\n=== DEBUG: MILO GERADO ===")
        print(Milo)


# Sistema de salvamento

def saveMilo(Milo):
    pastaSaves = Path("saves")
    pastaSaves.mkdir(exist_ok=True)

    arquivos = list(pastaSaves.glob("Milo_*.json"))
    numero = 1

    while (pastaSaves / f"Milo_{numero:03}.json").exists():
        numero += 1

    nomeArquivo = pastaSaves / f"Milo_{numero:03}.json"

    with open(nomeArquivo, "w", encoding="utf-8") as arquivo:
        json.dump(Milo, arquivo, ensure_ascii=False, indent=4)

    print(Fore.GREEN + f"Dados de Milo salvos em {nomeArquivo}!" + Style.RESET_ALL)


def listMilos():
    pastaSaves = Path("saves")
    pastaSaves.mkdir(exist_ok=True)

    arquivos = sorted(pastaSaves.glob("Milo_*.json"))

    return arquivos


def loadMilo(nomeArquivo):
    try:
        with open(nomeArquivo, "r", encoding="utf-8") as arquivo:
            MiloSalvo = json.load(arquivo)

        print(Fore.GREEN + "Dados de Milo carregados com sucesso!" + Style.RESET_ALL)
        return MiloSalvo

    except FileNotFoundError:
        print("Nenhum arquivo de save encontrado.")
        return None

    except (json.JSONDecodeError, OSError):
        print("Erro: arquivo de save inválido ou inacessível.")
        return None


# Menu de debug

def debugMenu():
    global Milo

    while True:
        print(Fore.CYAN + """
========================================
       TFR - DEBUG TERMINAL
========================================

1 - Checar Milos
2 - Carregar Milo
3 - Criar novo Milo
4 - Sair

========================================
""" + Style.RESET_ALL)

        escolha = input("> ")

        if escolha == "1":
            arquivos = listMilos()

            print(Fore.YELLOW + "\n=== MILOS REGISTRADOS ===" + Style.RESET_ALL)

            if not arquivos:
                print("Nenhum Milo encontrado.")
                continue

            for i, arquivo in enumerate(arquivos, 1):
                try:
                    with open(arquivo, "r", encoding="utf-8") as save:
                        dados = json.load(save)

                    print(f"""
{i} - {arquivo.name}
    Nome: {dados['name']}
    Proficiência: {dados['proeficiency']}
    Afinidade: {dados['affinities']}
    MOTHERBOARD: {dados['MOTHERBOARD']}
    GPU: {dados['stats']['GPU']}
""")

                except (json.JSONDecodeError, KeyError, TypeError):
                    print(f"{i} - {arquivo.name} [SAVE INVÁLIDO]")

        elif escolha == "2":
            arquivos = listMilos()

            if not arquivos:
                print("Não existem Milos para carregar.")
                continue

            print("\n=== SELECIONE UM MILO ===")

            for i, arquivo in enumerate(arquivos, 1):
                print(f"{i} - {arquivo.name}")

            selecao = input("> ")

            if not selecao.isdigit():
                print("Seleção inválida!")
                continue

            indice = int(selecao) - 1

            if indice < 0 or indice >= len(arquivos):
                print("Milo inexistente!")
                continue

            MiloCarregado = loadMilo(arquivos[indice])

            if MiloCarregado is not None:
                Milo = MiloCarregado

                print(Fore.GREEN + "\n=== MILO CARREGADO ===" + Style.RESET_ALL)
                print(json.dumps(Milo, ensure_ascii=False, indent=4))

        elif escolha == "3":
            Milo = deepcopy(MiloInicial)

            print("\nIniciando criação de novo Milo...")
            createChar()
            saveMilo(Milo)

        elif escolha == "4":
            print("Encerrando terminal TFR...")
            break

        else:
            print(Fore.RED + "Opção inválida!" + Style.RESET_ALL)


if __name__ == "__main__":
    if DEBUG == True:
        debugMenu()
    else:
        createChar()
        saveMilo(Milo)
