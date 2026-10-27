# Motor de efeitos do Tag Force Special — achados e roteiro

Análise de 2026-10-19 na ISO `Yu-Gi-Oh! ARC-V TFSP New_Cards.iso`.

## Onde estão os efeitos

- `PSP_GAME/SYSDIR/EBOOT.BIN` e `PSP_GAME/USRDIR/gmodule/rel_*.prx` estão como **ELF sem criptografia** (PRX de PSP, MIPS Allegrex, carregados na base 0).
- O motor de duelo é o `rel_DuelEng.prx`: 4,6 MB de código e cerca de 0,5 MB de tabelas.
- Ghidra 12.1.4 + `ghidra-allegrex` v21.4 (com a versão do `extension.properties` ajustada para 12.1.4). O projeto analisado fica em `re/ghidra/duel` e os scripts em `re/ghs/`.

## Como o motor associa carta → efeito

O motor é **orientado a tabelas indexadas pelo ID interno da carta** (14 bits, o mesmo do `CARD_Prop`):

| Tipo | Exemplos (vaddr) | Formato |
|---|---|---|
| Tabelas de rotinas | `0x485AE0` (2.721 reg.), `0x4998DC` (2.094), `0x48EBF8` (1.844), `0x4ADD60` (1.609), `0x4A5D30` (1.354), `0x47C668` (940) | registros de 12 ou 24 bytes: `u32 id` + ponteiros para funções do código |
| Listas de pertencimento | ~200 listas `u16` ordenadas | consultadas por `FUN_004daba8(id, lista, n)` (busca binária, 164 chamadas) |
| Casos especiais no código | `switch` por ID, por exemplo em `FUN_0019b8e4` | comparações diretas com IDs (`0x2890`, `0x2975`, …) |

- As consultas usam **busca binária com a quantidade fixa como imediato** no código (ex.: `0xAA1` para a tabela `0x485AE0`).
- Rotinas são compartilhadas entre cartas (ex.: `0xC20C4` é usada por 151 cartas) → existem peças genéricas que podem servir de base para compor efeitos.
- Inventário completo de referências: `re/ghidra/refmap.txt`.

## Infraestrutura de patch do motor (feita em 2026-10-19)

- `tagforce/prxpatch.py`: adiciona ao PRX um **4º segmento `PT_LOAD`** (`.tfdata`, logo após o `.bss`, vaddr `0x55BD30`) com uma seção `PSPREL` própria (`.rel.tfdata`). Os program headers e os cabeçalhos de seção vão para o fim do arquivo. O PPSSPP aplica relocações por seção, e o índice de segmento das relocações (`info >> 8` / `>> 16`) aponta para o segmento 3.
- `tagforce/effects.py`: `EnginePatch.add_effect(tipo, id, slot1..5)` e `set_param(id, valor)`. Copia as tabelas (contagem + linhas) para o segmento novo, insere as linhas em ordem, gera relocações `R_MIPS_32` para os ponteiros e reaponta os pares `lui`/`addiu` do despachante (`0x1A90FC`… e `0x1A92xx`) e da busca de parâmetros (`0xF48FC`/`0xF4908`/`0xF494C`, contagem em `0xF4904`/`0xF4948`).
- `tagforce/relocs.py`: pareia `HI16`/`LO16` pelo registrador base (o pareamento por ordem da lista dá falsos positivos).
- `tagforce/loadsim.py`: simulador do loader do PPSSPP (mesma regra de pareamento `HI16`→próximo `LO16`). Valida que a imagem carregada só difere nas instruções reapontadas.

Limites ainda abertos: as listas `u16` de pertencimento têm a contagem como imediato (mesma técnica do parâmetro); os IDs novos acima de 11657 dependem do `CARD_IntID` (8199 entradas = 11657−3459+1) e de constantes do EBOOT.

## Clonagem de efeito e listas (2026-10-19)

- Catálogo `re/ghidra/lists.json`: 419 listas/tabelas por ID com semântica confirmada pela função de consulta. `FUN_004daba8` (busca binária, n = itens), `FUN_00010f64` e `FUN_000288cc` (repassam n), `FUN_003b33f4` (= `j 0x4DABA8` com `srl a2,a2,1`, n = **bytes**), `FUN_004dabb0` (registros `id, tabela, n, tamanho`). 412 são realocáveis automaticamente; 7 são acessadas com deslocamento (manual). Descartadas: `0x471B98` (fora de ordem no próprio jogo) e outras 6 de semântica diferente.
- Tabela customizada `0x485AE0`: 2.722 registros de 12 bytes (2.719 + 3 sentinelas `0xFFFD…`), contagem fixa em `0x19B904` (n−1) e `0x19BA04` (n).
- `effects.clone_card(eng, patch, listas, doador, novo)` copia: linhas nas 5 tabelas de efeito, parâmetro, `0x485AE0` e todas as listas onde o doador aparece (inclusive registros com ponteiros, cujas relocações são replicadas). Validado por simulação para Sangan, MST e Pot of Greed.
- **Limite importante:** 5.378 das 6.525 cartas com efeito também têm **comparações diretas de ID no código** (ex.: Monster Reborn 7, Sangan 3). Clonar tabelas não reproduz esses casos.
  → Próximo passo: um **alias de efeito** no ponto onde o motor monta `ctx[0]`, traduzindo ID novo → ID-base (lookup numa tabela nossa no segmento `.tfdata`).

## Limite de cartas/IDs (2026-10-19)

- IDs válidos: 3459–11657 (`0xD83`–`0x2D89`), checados em ~160 imediatos espalhados por 15 módulos. Há **945 IDs livres** dentro da faixa (`IntID` = 0).
- `EBOOT FUN_0001ac0c`: índice = `IntID[id − 3459]`; registro = `Prop[índice]` (`DAT_0035321C`).
- `EBOOT FUN_0001ad98`: bit 0 do `w1` = **carta habilitada** (é o bit que a Konami usou para desativar cartas).
- **A coleção do jogador** fica no bloco de save em memória global do EBOOT, `0x2EE910 + 0x33A24 + índice × 4` (4 bytes por carta, quantidade em 2 bits). Ela é **indexada pelo índice do Prop**, então criar registros além de 7.255 avança sobre o que vem depois no save, e isso ainda é desconhecido. Precisa de verificação em tempo de execução (tamanho do save, uso da área seguinte).

## Investigação em tempo de execução (PPSSPP como depurador, 2026-10-19)

Ferramentas: `tools/ppsspp.py` (cliente do debugger WebSocket: botões, módulos, registradores, breakpoints), `tools/xwdshot.py` (captura da janela via XWayland), `tools/play.py` (sequência de botões + captura), `tools/probe_ctx.py`. O jogo é japonês (NPJH00142): **Círculo confirma, X cancela**. O "Duelo Livre → Modo Espectador" (IA × IA) dispara efeitos sem interação.

- Bases de carga observadas: `modehsys` (EBOOT) `0x08804000`; `modduel_eng` `0x09819300`.
- **Save**: `DATA0` tem 294.928 bytes (bloco de `0x48000` + 16, criptografado no arquivo); em memória fica em claro em `EBOOT + 0x2EE910 + slot×4` (slot 1 → `0x08AF2914`).
  - Coleção: `bloco + 0x33A24 + índice×4`, registro `{u16 quantidade (bits 8–14), u16 limite 0–3 (bits 0–1)}`.
  - **Depois do vetor (fim `0x3AB84`) há 9.010 bytes zerados até `0x3CEB6`** no jogo novo. Isso daria espaço para ~2.250 cartas, mas ainda é preciso confirmar que ninguém escreve ali (decks/receitas salvos?).
- **Contexto de efeito**: o despachante recebe contextos na pilha (ex.: `0x09FE1F50`, `0x09FE21C0`). Quem escreve `ctx[0]` é `FUN_000bd9f4(descritor, …)` (chamada de `FUN_001bf95c`), que monta o contexto a partir de um **descritor de 32 bits**: bits 0–15 ID, bit 31 jogador, e os demais bits zona/tipo. Depois ela chama `FUN_000bcc60(ctx)`.
  → O alias deve ficar onde os descritores são criados (próximo alvo).

## ✅ Alias de efeito nativo via `CARD_Same` (validado no jogo em 2026-10-19)

O jogo já tem um alias completo, usado pelas artes alternativas:

- `EBOOT FUN_0001b6ac(id)` (stub DuelEng `0x4DAB58`): busca binária no `CARD_Same` (`{filho, mãe, tipo}`, **ordenado por filho**). Se o byte baixo do tipo ≠ 0 (Alt Art #1–#7), devolve a **mãe**.
- `EBOOT FUN_0001b804(id)` (stub `0x4DAB70`): devolve o número da arte (o tipo), exceto `0x100` ("Treated As").
- `DuelEng FUN_000561ec` → `FUN_0001ab58(jogador, id_lógico, arte)`: cria a **instância** da carta (`DAT_005596d4[uid*2]`: bits 0–13 id lógico, bits 14–16 arte). Toda a lógica (tabelas, `switch` por ID, IA) usa o id lógico.
- O desenho (`rel_DuelDraw`, via 14 exportações da `libduel_eng_rel`) usa `FUN_0001b868(mãe, arte)`, que procura no `CARD_Same` o filho com aquela mãe e aquela arte e exibe **nome, arte e texto do filho**.

**Teste (`TFSP_poc_alias.iso`):** a única mudança foi `CARD_Same += {4909 MST, 4844 Pot of Greed, arte 1}`. No duelo espectador (Chazz × Crow), as 4 cópias de MST viraram instâncias `4844/arte 1`. A IA ativou uma delas, o jogo **exibiu "Mystical Space Typhoon"** e a resolução foi a do Pot of Greed (`ctx[0]=0x12EC`, mão 5→7, deck 34→32). Evidências em `docs/evidencias/alias-mst-como-pot-of-greed-*.png`.

Consequências:
- Uma carta nova pode herdar **100%** do efeito de qualquer carta do jogo (tabelas + casos especiais no código + IA) **sem nenhum patch no motor**: `carddb.add_alias(filho, mãe)`.
- Limite: 7 aliases por carta-mãe (3 bits de arte, descontando as artes que já existem).
- A lógica do duelo usa os dados da **mãe** (ATK/DEF/nível/atributo vêm da carta-base). O desenho usa o filho para nome, arte e texto. Os valores exibidos no duelo precisam ser verificados.
- Efeitos inéditos (sem carta-base no jogo) continuam exigindo o caminho do patch de motor (`effects.py` + rotinas novas).

## Roteiro

1. **Modo doadora** (sem patch no motor): a carta do EDOPro sobrescreve uma carta do jogo **com efeito parecido** e herda o efeito dela. Falta só a ferramenta que sugere as doadoras (comparação de texto/categoria EDOPro × descrições do jogo).
2. **Clonar efeito para um ID novo/vítima**: copiar as linhas da doadora em todas as tabelas e listas. Para isso é preciso:
   - realocar as tabelas para uma área anexada ao segmento do PRX, ajustando `p_filesz`/`p_memsz`;
   - corrigir os pares `lui`/`addiu` que apontam para cada tabela (as relocações do PRX continuam valendo, porque o deslocamento é relativo à base);
   - atualizar os imediatos de quantidade.
   O que não vem junto: os casos especiais escritos no código por ID.
3. **Efeitos novos**: documentar a "API" das rotinas genéricas (alvo, custo, destruir, buscar, invocar…) e compor rotinas novas, escritas em MIPS e anexadas ao PRX.
4. **Link**: exige zona extra de monstro, setas de Link e regras de invocação no motor (`rel_DuelEng`), além da interface de campo (`rel_DuelDraw`). É o item mais caro; só vale depois do 3.
