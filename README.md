<div align="center">

# ⚔️ TAGFORCE TOOLS

**Framework moderno de Engenharia Reversa, Injeção de Cartas Inéditas e Patching do Motor de Duelo para *Yu-Gi-Oh! ARC-V Tag Force Special* (PSP)**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Target Platform](https://img.shields.io/badge/platform-PSP%20%7C%20PPSSPP-003791.svg?style=for-the-badge&logo=playstation&logoColor=white)](https://www.playstation.com/)
[![Architecture](https://img.shields.io/badge/arch-MIPS%20Allegrex-brightgreen.svg?style=for-the-badge)](https://en.wikipedia.org/wiki/MIPS_architecture)
[![Database](https://img.shields.io/badge/database-EDOPro%20CDB-orange.svg?style=for-the-badge)](https://projectignis.github.io/)

</div>

---

> [!IMPORTANT]
> **O primeiro framework com expansão real de cartas e injeção de efeitos nativos:**
> Diferente de todas as ferramentas legadas da comunidade (que forçavam o modder a **sacrificar e substituir cartas originais** e não permitiam programar efeitos reais), o **TAGFORCE-TOOLS** expande a base do jogo com **IDs limpos e inéditos** (`3459..11657`), reconstrói os atlas de texturas DXT1 do zero e aplica patches binários diretamente no módulo executável do motor de duelo MIPS (`rel_DuelEng.prx`), permitindo **efeitos funcionais reais em duelos**.

> [!NOTE]
> **Nenhum arquivo protegido por direitos autorais é distribuído:**
> Este projeto não inclui ISOs do jogo, executáveis proprietários da Sony, arquivos da Konami ou chaves. O framework lê e injeta dados localmente na cópia legalmente obtida do seu jogo.

---

## 📸 Demonstração no Jogo

<div align="center">
  <img src="docs/evidencias/shiranui-artes-no-jogo.png" alt="Cartas Inéditas Shiranui adicionadas no Tag Force Special" width="100%">
  <p><i>Cartas inéditas do arquétipo Shiranui adicionadas com artes oficiais em alta definição, sem substituir nenhuma carta original.</i></p>
</div>

<div align="center">
  <table>
    <tr>
      <td align="center"><b>Efeito Ativando em Duelo Real</b></td>
      <td align="center"><b>Menu Nativo de Seleção de Efeito</b></td>
    </tr>
    <tr>
      <td><img src="docs/evidencias/squire-efeito-ativar.png" width="450px" alt="Ativação do efeito do Shiranui Squire"></td>
      <td><img src="docs/evidencias/squire-efeito-lista.png" width="450px" alt="Lista de efeitos nativos no motor do jogo"></td>
    </tr>
    <tr>
      <td align="center"><i>Prompt nativo de confirmação de efeito disparado pelo motor</i></td>
      <td align="center"><i>Seleção de efeito atômico registrado na tabela de despacho</i></td>
    </tr>
  </table>
</div>

---

## 🌟 Principais Recursos

- 🃏 **Zero Substituição de Cartas:** Alocação limpa de slots inéditos no banco de dados (`CARD_Prop`, `CARD_Name`, `CARD_Desc`, `CARD_Genre`, `CARD_Indx`, `CARD_IntID`), preservando 100% das mais de 7.000 cartas originais.
- ⚡ **Patching do Motor MIPS (`rel_DuelEng.prx`):** Criação e injeção de uma nova seção executável (`.tfdata` em `0x55BD30`) no motor de duelo com tabelas de critérios e despachos atômicos (Buscas no deck, renascimentos do GY, banimentos, destruição de alvos, etc.).
- 🎨 **Pipeline Gráfico DXT1 Matemático:** Conversão e empacotamento pixel-perfect dos pacotes `.cip` (`cardm_j.cip`, `cardh_j.cip`, `cardj256_j.cip`) com reordenação de tiles nativa do processador gráfico do PSP.
- 🌐 **Ponte com EDOPro & YGOPRODeck:** Importação automática de atributos, tipos, textos e passcodes diretamente de bancos `cards.cdb` do EDOPro e download automatizado de artes em alta definição.
- 🧪 **Ferramental de Inspeção e Testes Automatizados:** Scripts de validação em tempo de execução via PPSSPP (`tools/zones.py`, `tools/ppsspp.py`), monitorando a memória do duelo sem necessidade de cliques manuais.

---

## 🏗️ Como Funciona a Arquitetura

```
  [ EDOPro SQLite (cards.cdb) ] + [ YGOPRODeck HD Arts ]
                    │
                    ▼
          tagforce-tools pipeline
       ┌────────────┴────────────┐
       ▼                         ▼
 [ Camada de Banco & Imagem ]  [ Camada de Motor de Duelo ]
 ├── CARD_*.bin (Huffman)      ├── Patch em rel_DuelEng.prx
 ├── cardinfo_jpn.ehp          ├── Nova seção .tfdata (0x55BD30)
 └── DXT1 Atlas (.cip)         └── Tabelas de critérios e despacho
       └────────────┬────────────┘
                    ▼
          [ ISO Patching ]
                    │
                    ▼
  [ Yu-Gi-Oh! TFSP Modded ISO (PSP / PPSSPP) ]
```

### 1. Injeção de Efeitos sem Código Espaguete
O motor original do Tag Force Special possui rotinas nativas para praticamente todas as mecânicas atômicas de Yu-Gi-Oh!. O framework utiliza o padrão de **Gabarito de Ações (Donors)**:
* **Special Summon do GY:** Reutiliza rotinas nativas especializando critérios para o novo arquétipo.
* **Searchers do Deck:** Reutiliza despachos atômicos apontando para filtros com o parâmetro do arquétipo.
* **Gatilhos de Banimento:** Ganchos MIPS no manipulador de remoção de cartas (`BANISH 0x60B74`).

---

## 📊 Status de Implementação

| Componente | Status | O que faz |
|---|---|---|
| **Pipeline DXT1 / CIP** | ![100%](https://progress-bar.xyz/100/?width=100&style=square&progress_color=5cb85c) | Codificação, decodificação e reconstrução dos 3 pacotes de imagem |
| **Banco de Dados (EHP/BIN)** | ![100%](https://progress-bar.xyz/100/?width=100&style=square&progress_color=5cb85c) | Leitura, inserção de novos IDs e compressão Huffman dos textos |
| **Patcher PRX (.tfdata)** | ![100%](https://progress-bar.xyz/100/?width=100&style=square&progress_color=5cb85c) | Alocação de segmento, pareamento HI16/LO16 e relocações PSPREL |
| **Importador EDOPro** | ![100%](https://progress-bar.xyz/100/?width=100&style=square&progress_color=5cb85c) | Conversão automatizada de parâmetros e textos do `cards.cdb` |
| **Arquétipo Shiranui** | ![90%](https://progress-bar.xyz/100/?width=100&style=square&progress_color=5cb85c) | 21 cartas adicionadas com artes, dados e despachos de efeito |
| **Automação PPSSPP** | ![100%](https://progress-bar.xyz/100/?width=100&style=square&progress_color=5cb85c) | Inspeção de estado de zonas de campo, mão e cemitério em memória |

---

## 🚀 Como Utilizar

### Pré-requisitos
* Python 3.10 ou superior
* Pillow (`pip install Pillow`)
* NumPy (`pip install numpy`)
* Uma cópia limpa da ISO de *Yu-Gi-Oh! ARC-V Tag Force Special* (PSP)

### Linha de Comando Principal

```bash
# Inspecionar arquivos internos da ISO
python -m tagforce /caminho/para/tfsp.iso ls

# Buscar uma carta no banco de dados da ISO
python -m tagforce /caminho/para/tfsp.iso card "Dark Magician" --desc

# Comparar o banco do jogo com o banco do EDOPro
python -m tagforce /caminho/para/tfsp.iso diff --cdb ~/caminho/cards.cdb

# Construir a ISO com novas cartas e efeitos
python tagforce/shiranui.py
```

---

## 📚 Documentação Técnica

Para desenvolvedores e pesquisadores que queiram aprofundar na engenharia reversa do jogo:

* [`docs/PROGRESSO-E-PROXIMOS-PASSOS.md`](docs/PROGRESSO-E-PROXIMOS-PASSOS.md) — Guia mestre atualizado com todo o progresso, mapa de cartas e checklist de tarefas.
* [`docs/COMO-ADICIONAR-CARTAS.md`](docs/COMO-ADICIONAR-CARTAS.md) — Passo a passo para alocação de IDs limpos (`3459..11657`) e montagem dos pacotes `.cip`.
* [`docs/api-motor.md`](docs/api-motor.md) — Levantamento de rotinas, ponteiros e structs do executável `rel_DuelEng.prx`.
* [`docs/motor-de-efeitos.md`](docs/motor-de-efeitos.md) — Detalhamento técnico do patcher binário e tabelas de despacho MIPS.
* [`docs/engenharia-reversa-tfsp.md`](docs/engenharia-reversa-tfsp.md) — Análise comparativa das ferramentas legadas e documentação dos formatos.

---

## ⚖️ Aviso Legal & Direitos Autorais

* *Yu-Gi-Oh!* e *Yu-Gi-Oh! ARC-V Tag Force Special* são marcas registradas da **Konami Digital Entertainment** e **Studio Dice / Shueisha, TV Tokyo**.
* Este é um projeto de pesquisa e preservação mantido por fãs, de código aberto e sem fins lucrativos.
* Não distribua ISOs modificadas contendo materiais protegidos por direitos autorais. Utilize apenas com backups legítimos do seu próprio jogo.

---

## 👏 Créditos & Agradecimentos

* **Konami** pelo desenvolvimento da engine do Tag Force Special.
* Equipe do **[Project Ignis (EDOPro)](https://projectignis.github.io/)** pelo banco de dados unificado de cartas e scripts de regras.
* **[YGOPRODeck](https://ygoprodeck.com/)** pela API e acervo de artes de cartas em alta definição.
* Comunidade de engenharia reversa do **PSP** e desenvolvedores do emulador **PPSSPP**.
