# Esse arquivo é um placeholder para magias, skills e etc.
# Esse provavelmente não é a versão final; Funcionará só como uma "Lembrança" para o futuro

physical = {

}

spells = {

}

other = {
    "Restoration": {
        "desc": '''Uma magia de cura simples. Ganha um efeito diferente baseado em uma afinidade escolhida.
        Ao alcançar + nessa magia, aumenta o efeito extra em 25% do valor original, em ++ adiciona mais 25%
        e em +++ adiciona mais 50%.
        No entanto, para aumento de status, cada + aumenta o limite maximo do buff em +3
        
        a cada + a cura geral também é potencializada em 33% do seu valor original'''
        
        # Jade: Cura +15%
        # Crisoberilo: garante a proxima habilidade fisico +10% de dano
        # Safira: garante a proxima magia +10% de dano
        # Granda: garante um desconto de custo de 5% para a proxima habilidade fisica 
        # Sodalita: garante um desconto de custo de 5% para a proxima magia
        # Rubi: Aumenta o status CPU em +1 do alvo escolhido até o final da batalha (maximo 3)
        # Tanzanita: Aumenta o status GPU em +1 do alvo escolhido até o final da batalha (maximo 3)

    },

    "Kokuryū":{
    "desc": "Garante a o usuario ou um aliado escolhido uma chance de 20% de desviar ataques durante os próximos 3 turnos"
    # Cada + adiciona mais 10%, até 50%
    },

    "Love Love beam!!!":
    {"desc": "Causa dano especial baseado nos status CPU e GPU de todos os aliados da equipe",
    "Req":"Pelo menos 1 aliado"
    # até quatro aliados (party max lol) cada + vai reduzir em 1 a divisao do calculo ate 2
    # calculo dano: ((Sum(CpuAliados)+Sum(GpuAliados))/5 ) resto do calculo = o resto do calculo de dano normal
    },

    "Cosmic Relief":{
        "desc": "Escolhe uma Skill ou magia aleatoria da poll de magias e utiliza ela",
        "Extra": "O custo dessa magia é a media de uso de todas as skills possuida"

        # Magias e skills fisicas usam o mesmo coisa de custo baseado no chassis e RAM.
    },

    "Overclocker":{
    "desc":'''Melhora um status escolhido em +2 em si proprio ou um aliado.
    essa habilidade não pode ser utilizada mais de 3 vezes em um aliado, caso ela seja,
    o aliado escolhido perderá 25% de sua vida maxima e perdera -3 no status escolhido'''

    # Cada + aumenta em +1 o buff e -2 o debuff
    },

    "Life exchanger":{
    "desc":"Escolha um aliado e altere seu Hp com ele"

    # Cada + adiciona uma cura de 10% em ambos os alvos
    },

    "OVERLOAD!!!!!":{
    "desc":'''escolha um status, após isso, todos os outros status são fixos em 1 e o status escolhido 
    ganhara pontos extras igual a soma dos status perdidos. Após 3 turnos, os status voltam ao normal. e o usuario
    toma 75% do hp maximo como dano
    Essa habilidade só pode ser utilizada uma vez por batalha'''

    # Cada + reduz a penalidade de 75% em 25%. no +++ zera.
    },

    # territorio de boss secreto =3

    "Imbue":{
        "desc":'''escolha apenas uma arma, magia ou habilidade fisica, o dano daquela arma ou magia se 
        tornará de um elemento escolhido entre as afinidades possuidas'''
    
    # cada + aumenta o limite ao mesmo tempo em +1, até 4 ao mesmo tempo
    
    },

    "Detroit maelstrom":{
        "desc":'''Invoca uma ventania de resquicios da zona por 4 turnos
        quando ativar essa habilidade, um status do inimigo sera reduzido em 1 aleatoriamente por turno,
        até 10 pontos de status podem ser reduzidos por essa habilidade''' 


        # Esse é um pouco mais chato, mas vamo lá
        # cada + aumenta o limite de debuff em 10.
        # o primeiro + faz com que o maior status do inimigo seja o principal alvo do status
        # o segundo + aumenta em +1 o statud do inimigo reduzido para cada vez que essa habilidade for utilizada em uma batalha
        # o terceiro + aumenta o dano recebido por inimigos igual a (Status perdidos por essa habilidade)% (max 40%)
    },

    "Orchestra":{
        "desc":"Invoca um aliado animal que ataca independentemente, podendo invocar até dois aliados desse jeito"

        # cada + aumenta os status dos animais
    }

}

