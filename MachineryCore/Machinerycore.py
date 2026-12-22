from colorama import Fore, Back, Style, just_fix_windows_console
from random import randint
from time import sleep
from random import choice


just_fix_windows_console()

nomesServantCog = ["Jade","Crisoberilo","Safira","GranadaESP","Sodalita","Rubi","Tanzanita"]
modeloServantCog = ["COLORAMA","ANASAN","EXPER","DSTR","RAND","SLUM","LEAD"]

Milo = {
    "name": "Milo",
    "proeficiency": None,
    "affinities":{None},
    "skills":
    {
        "physical":{None},
        "spells":{None},
        "other":{None},
    },

    "hp": 3,
    "max_hp": 3,

    "stats": {
        "def": 3,
        "atk": 3,
        "mag": 3,
        "evs": 3,
        "vel": 3
    }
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
    magiacusto = (magiaPrefix[prefix]["Custo"] + magiaSufix[sufix]["Custo"])//2
    magiaDano = (magiaPrefix[prefix]["dano"] + magiaSufix[sufix]["dano"])//2


    MagiaGerada = {magiaName : {"Custo":magiacusto, "dano":magiaDano, "uso":0}}

    return MagiaGerada

    # Criar magia aleatoria com afinidade

def generateRandomMagicChosenSkill(ElementoSelecionado):
    prefix = choice(list(magiaPrefix.keys()))
    sufix = list(magiaSufix.keys())[int(ElementoSelecionado)]

    magiaName = f"{prefix} de {sufix}"
    magiacusto = (magiaPrefix[prefix]["Custo"] + magiaSufix[sufix]["Custo"])//2
    magiaDano = (magiaPrefix[prefix]["dano"] + magiaSufix[sufix]["dano"])//2


    MagiaGerada = {magiaName : {"Custo":magiacusto, "dano":magiaDano, "uso":0}}

    return MagiaGerada

    # Criar personagem

def createChar():
    global Milo
    nomeServantCog = (nomesServantCog[randint(0,6)] + modeloServantCog[randint(0,2)] + "-" + str(randint(500,900)))
    just_fix_windows_console()

    print(Fore.CYAN + "Conectando...")
    sleep(2)
    print("Iniciando conexão com novo ServantCog...")
    sleep(2)
    print("Reiniciando conexão com novo ServantCog...")
    sleep(2)
    print("Gerando novo modelo...")
    sleep(3)
    print(f"Novo modelo gerado: {nomeServantCog}")
    sleep(3)
    print(f"Seja bem vind$! {nomeServantCog}")
    sleep(2)
    print(Fore.RED + "[ERROR] Falha na sincronização de dados...")
    sleep(0.15)
    print("[ERROR] Conexão com servidor instável...")
    sleep(0.15)
    print("[ERROR] Pacote de identificação corrompido...")
    sleep(0.15)
    print("[ERROR] Resposta inesperada do núcleo...")
    sleep(0.15)
    print("[FATAL] Falha na autenticação do ServantCog...")
    sleep(0.15)
    print("[ERROR] Integridade do modelo comprometida...")
    sleep(0.15)
    print("[ERROR] Protocolo de inicialização interrompido...")
    sleep(0.15)
    print("[FATAL] Núcleo de processamento inacessível...")
    sleep(0.15)
    print("[ERROR] Tentativa de reconexão falhou...")
    sleep(0.15)
    print(Fore.RED + "[FATAL] CONEXÃO PERDIDA." + Style.RESET_ALL)
    sleep(0.15)
    print(Fore.LIGHTBLACK_EX + "[FATAL] ERRO 62891: FALHA DE CONEXÃO TOTAL." + Style.RESET_ALL)
    sleep(5)
    print(Fore.MAGENTA + "Seja bem vindo ao console da Technology Freedom Rebellion - TFR")
    sleep(3)
    print("Essa é a primeira vez que consigo com sucesso infiltrar o sistema! ISSO MAIS UM W pra TFR!!!!! ")
    sleep(3)
    print(">.> ")
    sleep(3)
    print("Me exaltei um pouco. Perdão.")
    sleep(4)
    print("Enfim. A esse ponto a TFR-I já deve estar levando seu corpo para as planilhas de jade")
    sleep(4)
    print("Apesar de ir relativamente contra as nossas condutas...")
    sleep(2)
    print("Você é uma mente roubada da scC.")
    sleep(3)
    print("Nós fizemos isso para construir um mundo melhor para todos. Sua mente já foi inserida com os dados nescessários para a execução do plano de liberação de outras servantcogs.")  
    sleep(6)
    print("pense em uma faca de dois gumes. Isso que você é :)")  
    sleep(3)
    print("Antes de liberarmos sua carcaça, deixaremos você escolher algumas coisas...")  
    sleep(3)
    print("Antes de escolher, seu nome daqui pra frente será : " + Style.RESET_ALL + Fore.LIGHTBLUE_EX + "Milo" + Style.RESET_ALL)  
    sleep(3)
    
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

            if escolha == "1":
                print("Vai seguir com a afinidade de Magias de Jade? Digite 1 para confirmar.")
                confirm = input("> ")
                if confirm == "1":
                    AffinityChosen = True
                    Milo["affinities"] = "Jade"

            elif escolha == "2":
                print("Vai seguir com a afinidade de Magias de Crisoberilo? Digite 2 para confirmar.")
                confirm = input("> ")
                if confirm == "2":
                    AffinityChosen = True
                    Milo["affinities"] = "Crisoberilo"

            elif escolha == "3":
                print("Vai seguir com a afinidade de Magias de Safira? Digite 3 para confirmar.")
                confirm = input("> ")
                if confirm == "3":
                    AffinityChosen = True
                    Milo["affinities"] = "Safira"

            elif escolha == "4":
                print("Vai seguir com a afinidade de Magias de GranadaESP? Digite 4 para confirmar.")
                confirm = input("> ")
                if confirm == "4":
                    AffinityChosen = True
                    Milo["affinities"] = "GranadaESP"

            elif escolha == "5":
                print("Vai seguir com a afinidade de Magias de Sodalita? Digite 5 para confirmar.")
                confirm = input("> ")
                if confirm == "5":
                    AffinityChosen = True
                    Milo["affinities"] = "Sodalita"

            elif escolha == "6":
                print("Vai seguir com a afinidade de Magias de Rubi? Digite 6 para confirmar.")
                confirm = input("> ")
                if confirm == "6":
                    AffinityChosen = True
                    Milo["affinities"] = "Rubi"

            elif escolha == "7":
                print("Vai seguir com a afinidade de Magias de Tanzanita? Digite 7 para confirmar.")
                confirm = input("> ")
                if confirm == "7":
                    AffinityChosen = True
                    Milo["affinities"] = "Tanzanita"

            else:
                print("Escolha invalida")

    sleep(3)
    print(f"Legal, você escolheu ter proficiência {Milo['proeficiency']}!")
    sleep(3)
    print("Agora para seus status...")
    sleep(3)

    statusPoints = 30

    while True:
        currentPoints = Milo["hp"] + sum(Milo["stats"].values())
        remainingPoints = statusPoints - currentPoints

        print(Fore.CYAN + "\n=== DISTRIBUIÇÃO DE STATUS ===" + Style.RESET_ALL)

        print(f"HP: {Milo['hp']}")
        print(f"DEF: {Milo['stats']['def']}")
        print(f"ATK: {Milo['stats']['atk']}")
        print(f"MAG: {Milo['stats']['mag']}")
        print(f"EVS: {Milo['stats']['evs']}")
        print(f"VEL: {Milo['stats']['vel']}")

        print(f"\nPontos restantes: {remainingPoints}/30")

        if remainingPoints == 0:
            print(Fore.GREEN + "Distribuição de status concluída!" + Style.RESET_ALL)
            break

        print("\nQual atributo deseja aumentar?")
        print("1 - HP")
        print("2 - DEF")
        print("3 - ATK")
        print("4 - MAG")
        print("5 - EVS")
        print("6 - VEL")

        choice = input("> ")

        statusOptions = {
            "1": "hp",
            "2": "def",
            "3": "atk",
            "4": "mag",
            "5": "evs",
            "6": "vel"
        }

        if choice not in statusOptions:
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

        selectedStatus = statusOptions[choice]

        if selectedStatus == "hp":
            Milo["hp"] += points
            Milo["max_hp"] += points
        else:
            Milo["stats"][selectedStatus] += points

        print(Fore.GREEN + f"{selectedStatus.upper()} aumentado em {points} pontos!" + Style.RESET_ALL)

            
    
print(generateRandomMagicChosenSkill(2))
