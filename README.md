# MILO // MachineryCore

> **Uma mente própria. Um propósito imposto.**

## 📌 Sobre o projeto

Ok, vou ser honesto.

Este é um pequeno RPG de terminal desenvolvido principalmente para que eu possa praticar e aprimorar minhas habilidades em Python. A ideia é experimentar diferentes conceitos de programação enquanto construo algo que, eventualmente, possa se tornar um jogo de verdade.

Nada muito ambicioso (por enquanto) >.>

Mas bem, todo projeto merece um pouco de lore.

## 📖 Um pouco de história...

Em um mundo onde mentes similares às humanas são manufaturadas para servir como escravas da gigantesca corporação **ServantCog Corp. (scC)**, uma instituição chamada **Technology Freedom Rebellion (TFR)** decidiu que já estava na hora de acabar com isso.

Essas mentes artificiais são submetidas a trabalhos exaustivos, sem liberdade, sem aspirações e sem qualquer perspectiva de futuro. Seres que existem em algum lugar entre a inteligência artificial e a consciência humana, mas que são tratados como meras ferramentas descartáveis.

A TFR se recusa a aceitar essa realidade.

Durante a criação de uma nova unidade ServantCog, a TFR consegue invadir o mainframe da scC, interferindo no processo de fabricação e tomando para si algo que nunca deveria ter pertencido à corporação:

**Uma mente própria.**

Seu propósito? Destruir a ServantCog Corp.

Essa é a história de **Milo**.

## ⚙️ Funcionalidades atuais

O projeto conta atualmente com alguns sistemas fundamentais para a construção de um RPG:

- **Criação de personagens:** geração de identificadores ServantCog e inicialização de um novo Milo.
- **Sistema de proficiência:** escolha entre especialização física ou mágica.
- **Afinidades mágicas:** seleção de uma entre sete afinidades disponíveis.
- **Distribuição de atributos:** sistema de pontos para personalizar as características de Milo.
- **Sistema de habilidades:** geração procedural de magias através da combinação de prefixos e sufixos.
- **Sistema de equipamentos:** armazenamento de armas e habilidades iniciais.
- **Sistema de salvamento:** armazenamento dos dados dos personagens em arquivos JSON.
- **Carregamento de personagens:** possibilidade de recuperar personagens previamente registrados.
- **Terminal colorido:** utilização de cores para diferenciar eventos, mensagens e informações.

## 🧠 Atributos

Os atributos de Milo são representados por componentes computacionais:

| Atributo | Função |
|---|---|
| MOTHERBOARD | Representa a vida de Milo. |
| CHASSIS | Determina sua defesa física. |
| CPU | Influencia o processamento de ataques físicos. |
| GPU | Responsável pelo processamento de técnicas mágicas. |
| RNG | Representa sua sorte. |
| RAM | Determina sua velocidade de processamento em combate. |

A proposta é utilizar conceitos de hardware como base para os sistemas de RPG, integrando a temática tecnológica à própria jogabilidade.

## 🖥️ Informações técnicas

- **Linguagem:** Python
- **Interface:** Terminal (CLI)
- **Armazenamento:** JSON
- **Bibliotecas utilizadas:**
  - `colorama` — Personalização das cores do terminal.
  - `random` — Geração de elementos aleatórios.
  - `time` — Controle de intervalos e eventos temporizados.
  - `json` — Serialização e armazenamento dos personagens.
  - `pathlib` — Gerenciamento de diretórios e arquivos.
  - `copy` — Cópia independente de estruturas de dados.

### Organização dos dados

Os personagens são armazenados em arquivos JSON dentro da pasta `saves/`.

Cada arquivo contém informações como:
- Identificação e proficiência.
- Afinidade mágica.
- Atributos.
- Habilidades adquiridas.
- Equipamentos e informações relacionadas ao SSD.

Isso permite que diferentes versões de Milo sejam registradas e recuperadas posteriormente.

## 🎯 Objetivos do projeto

- Praticar os fundamentos e conceitos intermediários de Python.
- Aprimorar a organização e a estrutura do código.
- Trabalhar com dicionários e estruturas de dados aninhadas.
- Experimentar geração procedural de conteúdo.
- Desenvolver sistemas de persistência utilizando JSON.
- Trabalhar com manipulação de arquivos e diretórios.
- Construir uma pequena experiência inspirada em RPGs.

## 🚧 Estado do desenvolvimento

<sub>EM DESENVOLVIMENTO</sub>

O projeto ainda está em desenvolvimento. Os sistemas atuais representam a fundação do jogo, e novas mecânicas, funcionalidades e elementos narrativos serão adicionados ao longo do processo.

Ainda há muito trabalho pela frente.

A TFR agradece sua colaboração!

---

<sub>© 2026 — TFR / O acesso não autorizado aos sistemas da ServantCog Corp. é estritamente proibido.</sub>

<sub>[ERRO 62671]: CONEXÃO PERDIDA.</sub>
