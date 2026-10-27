# Guia Mestre: Progresso e Próximos Passos dos Efeitos Shiranui no TFSP

Este documento detalha **todo o progresso realizado**, a **tabela de índices de documentação**, o **padrão rigoroso de adição e replicação de comportamento de cartas**, a **arquitetura de engenharia reversa do motor de duelo (`rel_DuelEng.prx`)**, o **estado exato de cada uma das 21 cartas Shiranui** e os **próximos passos práticos**, permitindo que qualquer modelo ou agente continue o desenvolvimento diretamente sem perda de contexto.

---

## 📑 Tabela de Índices de Documentação (Para que serve cada `.md`)

A tabela abaixo orienta onde consultar cada aspecto específico do projeto de acordo com a ação a ser executada:

| Ação Desejada | Arquivo de Referência | Descrição do Conteúdo |
|---|---|---|
| **Visão Geral, Status e Próximos Passos** | [`docs/PROGRESSO-E-PROXIMOS-PASSOS.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/PROGRESSO-E-PROXIMOS-PASSOS.md) | **(Este documento)** Guia mestre atualizado com todo o progresso, arquitetura, mapa das 21 cartas e checklist de tarefas. |
| **Padrão de Dados, IDs e Imagens** | [`docs/COMO-ADICIONAR-CARTAS.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/COMO-ADICIONAR-CARTAS.md) | Passo a passo de extração do EDOPro CDB, alocação de IDs limpos (`3459..11657`), empacotamento nos 3 pacotes `.cip` (DXT1) e tabelas `CARD_*.bin`. |
| **API e Estrutura do Motor de Duelo** | [`docs/api-motor.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/api-motor.md) | Levantamento de endereços e rotinas de `rel_DuelEng.prx`: estrutura do `ushort *ctx`, tabelas de efeito e funções nativas de estado de duelo. |
| **Patcher e Despacho de Efeitos** | [`docs/motor-de-efeitos.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/motor-de-efeitos.md) | Detalhamento técnico da infraestrutura do patcher: criação do segmento `.tfdata` (`0x55BD30`), relocações `PSPREL` e pareamento `HI16/LO16`. |
| **Contexto Histórico das Ferramentas da Comunidade** | [`docs/engenharia-reversa-tfsp.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/engenharia-reversa-tfsp.md) | Engenharia reversa das ferramentas legadas do Windows (`TFSP_Card_Editor_V3.1`, `EHPTool`, limitações antigas superadas por este projeto). |
| **Acompanhamento do Turno e Tarefas Ativas** | [`task.md`](file:///home/borgarelli/.gemini/antigravity/brain/09bd4b49-4a7b-4f5a-b307-7e183c432fcc/task.md) | Artefato interativo de status atualizado a cada ciclo de execução para o usuário. |

---

## 1. Princípios e Regras Fundamentais do Projeto

1. **NUNCA Sobrescrever ou Substituir Cartas Existentes:**
   - O projeto adiciona cartas novas como entradas inéditas no banco de dados (`CARD_Prop/Genre/Indx/Name/Desc/IntID/Sort/Sort2/Pack`), novos slots nos atlas gráficos (`cardm_j.cip`, `cardh_j.cip`, `cardj256_j.cip`) e novas linhas nas tabelas de despacho do motor.
   - Nenhuma carta original (nem *Tomato Token* `3515`, nem nenhuma outra) deve ser sacrificada ou alterada.
   - O conceito de "doadora" (`donor` em [`tagforce/effects.py:clone_card`](file:///home/borgarelli/projetos/tagforce-tools/tagforce/effects.py#L89)) é utilizado **estritamente como gabarito** para copiar ponteiros de funções nativas, listas e flags para novas linhas alocadas aos novos IDs (`3487..3545`).
2. **Preservação da ISO Base:**
   - A ISO original em `/home/borgarelli/Downloads/TFSP_Card_Editor/Yu-Gi-Oh! ARC-V TFSP New_Cards.iso` **nunca deve ser modificada diretamente**.
   - As compilações geram uma nova ISO de saída (ex: `/home/borgarelli/Downloads/TFSP_Card_Editor/TFSP_efeitos_shiranui.iso`).
3. **Preservação do Algoritmo de Imagens:**
   - A lógica de codificação e layout do atlas de texturas DXT1 em [`tagforce/images.py`](file:///home/borgarelli/projetos/tagforce-tools/tagforce/images.py) foi calibrada pixel a pixel no jogo real. **Não altere** essa lógica.
4. **Metodologia de Teste no PPSSPP:**
   - Testar minimizando interações manuais de cursor/botão na interface (`feedback-tagforce-teste-sem-ficar-navegando.md`).
   - A validação deve ser realizada primordialmente inspecionando o estado da memória via [`tools/zones.py`](file:///home/borgarelli/projetos/tagforce-tools/tools/zones.py) e [`tools/ppsspp.py`](file:///home/borgarelli/projetos/tagforce-tools/tools/ppsspp.py).

---

## 2. O Padrão Rigoroso de Replicação de Comportamento (Gabarito de Ações)

O jogo *Tag Force Special* possui mais de **7.000 cartas nativas totalmente implementadas**. Na prática, **praticamente todas as mecânicas atômicas de Yu-Gi-Oh! já existem no código do motor**.

Por isso, **o padrão mandatório para implementar qualquer carta nova (monstro, magia ou armadilha) é REPLICAR o comportamento de uma carta existente que faça a mesma ação atômica**, apenas especializando o critério/filtro de alvo:

### Exemplos Práticos do Padrão:

1. **"Monstro que renasce selecionando um Shiranui do GY":**
   - **Comportamento atômico:** Invocação-Especial a partir do Cemitério.
   - **Como fazer:** Replicar o comportamento de cartas como *Monster Reborn* / *Lumina* / *Tour Guide* (`9702`). Em vez de inventar uma rotina em assembly do zero, reaproveitamos o tratador nativo de renascimento (`0x0F704C` ou `0x0F6494`), configurando na tabela de critérios `0x485AE0` o arquétipo Shiranui (`231`) com a flag de monstro no GY (`0x18BD3C` / `0x183430`).
2. **"Buscar carta do arquétipo do Deck para a mão":**
   - **Comportamento atômico:** Busca e adição do Deck à mão (Searcher).
   - **Como fazer:** Replicar o comportamento de cartas como *Reinforcement of the Army* ou *Synchro Fusionist* (`8966`). Utiliza-se a função nativa de busca `0x0FCEBC` ou `0x0F920C`, apontando o critério para `CRIT_SEARCH_DECK (0x183670)` com o parâmetro `231` (Shiranui).
3. **"Mudar a posição de batalha de um monstro no campo":**
   - **Comportamento atômico:** Alvejar 1 monstro em campo e alterar sua posição (Ataque ↔ Defesa).
   - **Como fazer:** Replicar o comportamento de *Evolsaur Vulcano* (`9737`). Copia-se a linha tipo 1 `(0xF7F24, 0xA13CC, 0x1A85E4, ASK_OPTIONAL, 0x16FFF0)` (usado em *Shiranui Swordsaga* `3528`).
4. **"Tributar monstro do seu tipo para invocar do Deck":**
   - **Comportamento atômico:** Custo de tributar monstro que satisfaça um tipo + Invocação-Especial do Deck.
   - **Como fazer:** Replicar o comportamento de *Lonefire Blossom* (`7568`). Reutiliza-se a linha tipo 3 `(0xFBCDC, custo, 0xC418C, 0xAF3D0, 0)` e especializa-se o filtro de custo para checar Zumbi via `tf_check_race(player, zone, 2)` (usado em *Shiranui Solitaire* `3543`).
5. **"Armadilha que tributa 1 monstro e destrói 2 cartas no campo" (ex: *Swallow's Slash*):**
   - **Comportamento atômico:** Custo de tributar + seleção de 2 alvos para destruição.
   - **Como fazer:** Replicar o comportamento de *Icarus Attack* (`7030`) na tabela DISPATCH tipo 0 (`0x48EBB0`).

### O Fluxo Padronizado em 5 Etapas para Toda Nova Carta:
1. **Identificar a Ação e a Doadora:** Usar `python3 tools/donors.py "termo1" "termo2"` para encontrar a carta que já executa exatamente a ação desejada no jogo.
2. **Inspecionar a Linha e Tabela:** Descobrir em qual tabela DISPATCH (0, 1, 2 ou 3) a doadora opera e quais ponteiros estão nos seus 5 slots (`python3 scratch/crit.py <donor_id>`).
3. **Clonar/Instanciar para o Novo ID:** Usar `clone_card` para replicar listas de engine e registrar a linha de efeito com `p.add_effect` ou `_replace_effect_row`.
4. **Configurar Critérios e Alvos:** Inserir a entrada na tabela de critérios `0x485AE0` (definindo o arquétipo `231`, raça Zumbi, restrição "exceto ela mesma", etc.) ou nas tabelas de modificador de ATK (`0x473AC4`) e alvos (`0x475840`).
5. **Compilar e Validar:** Executar o pipeline unificado `build_iso` que empacota banco de dados, texturas, arquétipos e PRX sem tocar em nenhuma carta existente.

---

## 3. Mapa das 21 Cartas Shiranui no TFSP

Todas as 21 cartas (20 do EDOPro + 1 Token dedicado) utilizam IDs limpos (`clean_free_ids(db)` entre `3487` e `3545`) e pertencem ao arquétipo `231` (`0xE7`) em `CARD_Named.bin`:

| Passcode | Card ID | Nome | Tipo / Subtipo | Atributo / Nível | ATK / DEF | Grupos de Efeito |
|---|---|---|---|---|---|---|
| `26326542` | `3545` (`0xDD9`) | **Shiranui Token** | Monstro / Normal / Token | FOGO / Lv 1 | 0 / 0 | Token de Swordsaga |
| `40005099` | `3533` (`0xDCD`) | **Shiranui Squire** | Monstro / Efeito | FOGO / Lv 4 | 600 / 0 | G1 (Banida), G2 (NS) |
| `07563579` | `3544` (`0xDD8`) | **Shiranui Spiritmaster** | Monstro / Efeito | FOGO / Lv 4 | 1500 / 0 | G1 (Banida), G2 (NS) |
| `00477909` | `3543` (`0xDD7`) | **Shiranui Solitaire** | Monstro / Efeito | FOGO / Lv 4 | 500 / 0 | G1 (Banida), G3 (Campo) |
| `60953949` | `3529` (`0xDC9`) | **Shiranui Samurai** | Monstro / Efeito | FOGO / Lv 4 | 1800 / 0 | G1 (Banida), G3 (Rápido Campo) |
| `33508719` | `3537` (`0xDD1`) | **Shiranui Smith** | Monstro / Efeito | FOGO / Lv 4 | 1000 / 0 | G1 (Banida), G2 (Matéria Sincro) |
| `97268402` | `3488` (`0xDA0`) | **Shiranui Swordmaster** | Monstro / Efeito | FOGO / Lv 2 | 600 / 0 | G1 (Banida), G3 (GY) |
| `88643525` | `3530` (`0xDCA`) | **Shiranui Spectralsword** | Monstro / Regulador / Efeito | FOGO / Lv 2 | 800 / 0 | G3 (GY) |
| `14821890` | `3541` (`0xDD5`) | **Shiranui Spectralsword Shade** | Monstro / Regulador / Efeito | FOGO / Lv 3 | 800 / 0 | G3 (Campo) |
| `92731385` | `3528` (`0xDC8`) | **Shiranui Swordsaga** | Monstro / Sincro / Efeito | FOGO / Lv 5 | 1900 / 0 | G1 (Banida), G2 (SS), G4 |
| `58820853` | `3535` (`0xDCF`) | **Shiranui Samuraisaga** | Monstro / Sincro / Efeito | FOGO / Lv 6 | 2500 / 0 | G1 (Banida), G3 (Rápido Campo), G4 |
| `21044178` | `3534` (`0xDCE`) | **Shiranui Squiresaga** | Monstro / Sincro / Efeito | FOGO / Lv 7 | 2100 / 0 | G3 (Campo OPT), G4 |
| `39897277` | `3542` (`0xDD6`) | **Shiranui Shogunsaga** | Monstro / Sincro / Efeito | FOGO / Lv 8 | 3000 / 0 | G2 (SS), G2 (Destruição), G4 |
| `08809344` | `3536` (`0xDD0`) | **Shiranui Sunsaga** | Monstro / Sincro / Efeito | FOGO / Lv 10 | 3500 / 0 | G2 (SS), G2 (Proteção Contínua), G4 |
| `00877653` | `3487` (`0xD9F`) | **Shiranui Style Swallow's Slash** | Armadilha Normal | — | — | G4 (Armadilha) |
| `42880485` | `3527` (`0xDC7`) | **Ghost Meets Girl - A Shiranui's Story** | Magia Rápida | — | — | G4 (Magia) |
| `05864182` | `3531` (`0xDCB`) | **Shiranui Style Synthesis** | Magia de Campo | — | — | G4 (Magia de Campo) |
| `41872150` | `3532` (`0xDCC`) | **Shiranui Style Solemnity** | Magia Contínua | — | — | G4 (Magia Contínua) |
| `06232355` | `3538` (`0xDD2`) | **Ghost Meets Girl - Mayakashi Shiranui Saga** | Armadilha Normal | — | — | G4 (Armadilha) |
| `43644025` | `3539` (`0xDD3`) | **Shiranui Style Success** | Armadilha Normal | — | — | G4 (Armadilha) |
| `79034984` | `3540` (`0xDD4`) | **Shiranui Style Samsara** | Armadilha Contínua | — | — | G4 (Armadilha Contínua) |

---

## 3. Arquitetura do Motor de Duelo (`rel_DuelEng.prx`)

### 3.1. Convenção de Chamada MIPS (PSP vs O32)
- No PSP (MIPS 32-bit), o motor de duelo segue a convenção onde os primeiros 4 argumentos vão em `$a0..$a3`, e o **5º e 6º argumentos vão nos registradores temporários `$t0` e `$t1`**.
- Compiladores C modernos (como Zig/Clang com `-target mipsel-freestanding-none`) utilizam a ABI O32 padrão, passando argumentos além do 4º pela pilha (`sp + 16`, `sp + 20`).
- **Solução implementada em [`effects_src/tf.h`](file:///home/borgarelli/projetos/tagforce-tools/effects_src/tf.h):**
  - `tf_ecall6`: Trampolim em assembly que lê os argumentos 5 e 6 da pilha C e os transfere para `$t0` e `$t1` antes de chamar uma função do motor.
  - `TF_ENTRY6(name, impl)`: Wrapper de ponto de entrada exportado para o motor que preserva `$t0` e `$t1` e os coloca na pilha para a função C correspondente.

### 3.2. As 4 Tabelas de Efeito (DISPATCH)
O despachante nativo `FUN_001a90c4(ctx)` indexa tabelas de 24 bytes por registro (`struct { u32 id, u32 slot0..slot4 }`):
- **Tipo 0 (`0x48EBB0`):** Magias e Armadilhas (ativações normais).
- **Tipo 1 (`0x4998DC`):** Gatilhos de Invocação no Campo (Normal Summon `ctx[3] == 1`, Special Summon `ctx[3] == 2` ou `3`).
- **Tipo 2 (`0x4A5D30`):** Gatilhos fora do campo / cemitério / banimento (ou tipo 0 quando `ctx[3] == 0x26`).
- **Tipo 3 (`0x4ADD60`):** Efeitos de Ignição / Rápidos no Campo (`ctx[3] == 0x26`).

**Funções padrão dos 5 slots:**
- `slot0`: Resolução (`resolve`).
- `slot1`: Custo / Alvo na ativação (`cost` / `target`).
- `slot2`: Condição de ativação (`can_activate`).
- `slot3`: Pergunta opcional (`ask_optional = 0x0A924C` ou obrigatório `0`).
- `slot4`: Seletor de alvo da interface / filtro de zona (`select_target`).

### 3.3. Tabela de Critérios de Busca e Invocação (`0x485AE0`)
Localizada em `0x485AE0` (`CRITERIA_TABLE`, `n = 0xAA2`, `stride = 12` bytes: `struct { u16 card_id, u16 param, u32 func, u32 flags }`).

**Decodificação completa da bitmask `flags` (`FUN_00181400`):**
- `0x00000002`: Tipo Monstro
- `0x00000004`: Tipo Magia
- `0x00000008`: Tipo Armadilha
- `0x00000010`: Match exato do Card ID
- `0x00000020`: Exceto a própria carta (`except self`)
- `0x00000400`: Monstro Regulador (Tuner)
- `0x00000800`: Pode ser Invocado por Invocação-Especial (`0x04A78C`)
- `0x00001000`: Pode ser Invocado em Posição de Defesa (`0x0499D8`)
- `0x00002000`: ATK <= 1500
- `0x00010000`: Alvejável (`0x036C00`)
- `0x003C0000`: Nível (`(flags & 0x3C0000) >> 18`)
- `0x00400000`: Nível maior ou igual (>=)
- `0x00800000`: Nível menor ou igual (<=)
- `0x04000000`: Atributo FOGO (`FIRE = 4 << 24`)
- `0x10000000`: Tipo ZUMBI (`ZOMBIE = 2 << 27`)

**Principais Funções de Critério Nativo (`func`):**
- `0x1877B0`: Invocação da Mão ou Deck (`CRIT_SUMMON_HAND_DECK`).
- `0x18BD3C`: Invocação da Mão ou Cemitério (`CRIT_SUMMON_HAND_GY`).
- `0x18BB18`: Invocação do Deck com checagem de DEF exata (`CRIT_DECK_DEF_EQ`).
- `0x183670`: Busca do Deck para a Mão (`CRIT_SEARCH_DECK`).
- `0x183430`: Monstro do Cemitério (`CRIT_GY_MONSTER`).
- `0x18973C`: Monstro Banido (`CRIT_BANISHED`).
- `0x183864`: Adicionar do Cemitério para a Mão.

### 3.4. Mecanismos de Seleção Múltipla
1. **Seletor de Linha de Efeito (`0x48E8A0`, `ROW_SELECT_TABLE`):**
   - Entrada: `<HH` (`card_id, event`). Tamanho `0x5F`, passo 4.
   - Em `FUN_001a85ec`, se `ctx[3] == event`, seleciona a **Linha 1** no `DISPATCH`; caso contrário, seleciona a **Linha 0**.
   - Utilizado quando uma carta possui dois gatilhos no mesmo tipo de tabela (ex: *Smith* tem Matéria Sincro `ctx[3] == 9` e Banimento `ctx[3] == 0x20`).
2. **Seletor de Critério de Busca (`0x48DB50`, `CRIT_SELECT_TABLE`):**
   - Entrada: `<H` (`card_id`). Tamanho `0x8E`, passo 2.
   - Em `FUN_0019b8e4`, consulta a função de filtro `FUN_00170050(ctx)`. Se o retorno for `0`, utiliza o **Critério 0** da tabela `0x485AE0`; se for diferente de `0`, utiliza o **Critério 1**.
   - Para cartas com efeitos múltiplos (ex: *Solitaire*, *Shogunsaga*), interceptamos `FUN_00170050` com `tf_hook_effect_filter` para retornar `1` quando o efeito ativado for o secundário.

### 3.5. Outras Tabelas Dedicadas
- **Tabela de Tokens (`0x472198`, `TOKEN_TABLE`):** `n = 0x67, stride = 8` (`card_id, token_id, qty, pos`). Permite que novas cartas invoquem tokens sem sobrescrever entradas existentes.
- **Tabela de Modificação de ATK (`0x473AC4`, `ATK_TABLE`):** `n = 0xCF, stride = 6` (`card_id, atk, 0`). Quando configurada com `atk = 1`, aceita ganho dinâmico via `FUN_0005dc7c(player, zone, card_id, 2, amount)`.
- **Tabela de Alvo de Efeito de ATK (`0x475840`, `TARGET_TABLE`):** `n = 0x27B, stride = 12` (`card_id, player_mode, filter_flags, 0x414`).
- **Tabela de Gatilhos Automáticos (`0x474AF8`, `TRIGGER_TABLE`):** Trampolim em `0x0660E0` que despacha eventos para a fila de gatilhos (`0xC04` = destruído e enviado ao GY, `0x800` = banido).

---

## 4. Estado Atual das Implementações

### Grupo 1: Todos os 8 Efeitos de Banimento (100% Concluído)
Todos os 8 monstros acionam seus efeitos imediatamente ao serem banidos através do gancho `tf_hook_banish` em `0x060B74` que despacha o evento `TF_EVENT_BANISHED (0x40510000)`:
1. `3533` **Squire:** Compra 1 carta e descarta 1 carta (`shiranui_squire.c` + máquina de estados `tf_state`).
2. `3529` **Samurai:** Alvo: 1 monstro Shiranui no GY (exceto ela); adiciona à mão (`0xFAE10` + critério `(231, 0x183864, 0x10022)`).
3. `3544` **Spiritmaster:** Alvo: 1 carta com face para cima do oponente; destrói (`0xF10C8, 0x99A4C, 0, ASK_OPTIONAL, 0x170028`).
4. `3543` **Solitaire:** Alvo: 1 Shiranui banido (exceto ela); Special Summon (`0xF6C5C` + critério `(231, 0x18973C, 0x10022)`).
5. `3488` **Swordmaster:** Alvo: 1 Zumbi seu; +600 ATK até o fim do turno (`0xFB3A0` + `0x473AC4: (3488, 600, 0)` + `0x475840`).
6. `3535` **Samuraisaga:** Alvo: 1 monstro virado para cima do oponente; -500 ATK (`0xFB098` + `0x473AC4: (3535, -500, 0)`).
7. `3528` **Swordsaga:** Invoca por Invocação-Especial 1 **Shiranui Token** (`3545`) (`0xF8738` + `0x472198: (3528, 3545, 1, 2)`).
8. `3537` **Smith:** Zumbis controlados não são destruídos por batalha neste turno (`0xFCEBC` + hook `tf_check_battle_destroy` em `0x1B00DC`).

### Grupo 2: Invocação, Matéria Sincro e Destruição (Quase 100%)
1. `3533` **Squire (Normal Summon):** Special Summon 1 `Shiranui Spectralsword` (`3530`) da mão ou Deck (`CRIT_SUMMON_HAND_DECK`).
2. `3544` **Spiritmaster (Normal Summon):** Special Summon 1 Shiranui da mão ou GY exceto ele mesmo (`CRIT_SUMMON_HAND_GY`, flags `0x22`).
3. `3528` **Swordsaga (Special Summon):** Alvo: 1 monstro no campo; altera posição de batalha (`0xF7F24, 0xA13CC, 0x1A85E4, ASK_OPTIONAL, 0x16FFF0`).
4. `3537` **Smith (Matéria Sincro enviada ao GY):** Busca 1 carta Shiranui do Deck para a mão (`CRIT_SEARCH_DECK`, flags `0x2E` + gancho em `0x1F73E4`).
5. `3542` **Shogunsaga:**
   - **Special Summon:** Bane 1 Zumbi do GY como custo via `shiranui_shogunsaga_cost` (lê ATK original de `0x4DAB20` antes de banir) e ganha esse valor de ATK na resolução via `shiranui_shogunsaga_resolve` (`tf_mod` com modo 2 e entrada dinâmica `(3542, 1, 0)` em `0x473AC4`).
   - **Destruído e enviado ao GY:** Gatilho `0xC04` em `0x474AF8`, devolve 1 Zumbi banido com DEF 0 ao GY via `0x111328` e critério `shiranui_crit_banished_def0` em `0x485AE0`.
6. `3536` **Sunsaga (Pendente):**
   - **Special Summon:** Devolver Monstros Sincro Zumbi banidos/GY ao Extra Deck e destruir cartas do oponente até a quantidade devolvida.
   - **Proteção Contínua:** Se um ou mais monstros Zumbi fossem destruídos em campo, banir 1 monstro Shiranui do GY em substituição.

### Grupo 3: Efeitos de Campo e GY (Em Andamento)
1. `3543` **Solitaire (Campo):** Tributa 1 Zumbi; Invoca por Invocação-Especial 1 Regulador Zumbi com DEF 0 do Deck (`shiranui_solitaire_cost` + critério `CRIT_DECK_DEF_EQ`).
2. `3488` **Swordmaster (GY):** Se controlar 2+ monstros Shiranui, Special Summon do GY (adicionar hook em `0x4DAD00` para retornar `1` quando a carta estiver no GY, resolvendo via `0x0F704C` com marcador `0x1E15`).
3. `3530` **Spectralsword (GY):** Banir a si + 1 Zumbi não-regulador do GY; Special Summon 1 Sincro Zumbi do Extra Deck cujo Nível seja igual à soma dos dois.
4. `3541` **Spectralsword Shade (Campo):** Tributar a si; Special Summon de até 2 monstros Zumbi banidos com DEF 0 em Posição de Defesa.
5. `3529` **Samurai (Efeito Rápido - Campo):** Banir 1 Zumbi do GY; ganha 600 ATK e bane monstros que batalharem com ele.
6. `3534` **Squiresaga (Campo OPT):** Banir 1 monstro virado para cima do campo ou do GY; aplicar sequencialmente bônus de ATK (+300 para todos), destruir Magia/Armadilha e destruir monstro de acordo com o monstro banido.
7. `3535` **Samuraisaga (Efeito Rápido - Campo):** Devolve 1 Zumbi banido ao Deck; muda a posição de monstros do oponente com ATK menor ou igual para Defesa.

### Grupo 4: Requisitos Sincro e Magias/Armadilhas (7 Cartas)
1. **Requisitos de Invocação Sincro:** Ajustar os materiais para `3528`, `3534`, `3535`, `3536`, `3542` (1 Regulador Zumbi + 1+ não-Reguladores Zumbi).
2. **Magias e Armadilhas (`DISPATCH` Tipo 0 `0x48EBB0`):**
   - `3487` **Shiranui Style Swallow's Slash:** Tributar 1 Zumbi; destruir 2 cartas no campo e banir 1 monstro Shiranui do Deck.
   - `3527` **Ghost Meets Girl - A Shiranui's Story:** Descartar 1 carta; invocar Shiranui/Mayakashi e aplicar restrição.
   - `3531` **Shiranui Style Synthesis:** Efeito contínuo e ignição no campo.
   - `3532` **Shiranui Style Solemnity:** Efeito contínuo e ignição no campo.
   - `3538` **Ghost Meets Girl - Masterful Mayakashi Shiranui Saga:** Tributar monstro Mayakashi/Shiranui; aplicar bloqueio.
   - `3539` **Shiranui Style Success:** Campo (Invocação Especial) e GY (banir para proteger monstro Zumbi).
   - `3540` **Shiranui Style Samsara:** Proteção e reposição contínua.

---

## 1. Onde Estamos Agora / Progresso Atual (Ponto de Retomada Exato)

Se qualquer agente ou desenvolvedor assumir o projeto a partir deste exato momento, este é o estado preciso de onde o trabalho parou e onde deve ser retomado:

- **Diretório de Trabalho:** `/home/borgarelli/projetos/tagforce-tools`
- **Última Modificação Concluída e Compilada com Sucesso:**
  - Implementação completa do **`3542` Shiranui Shogunsaga** (Grupo 2):
    - *Invocação Especial:* Custo em C [`shiranui_shogunsaga_cost`](file:///home/borgarelli/projetos/tagforce-tools/effects_src/shiranui_extra.c#L18) (lê o ATK original de `0x4DAB20` antes do motor banir a carta do GY) + Resolução em C [`shiranui_shogunsaga_resolve`](file:///home/borgarelli/projetos/tagforce-tools/effects_src/shiranui_extra.c#L27) (aplica o bônus via `tf_mod` no modo 2 com entrada dinâmica na tabela `0x473AC4`).
    - *Destruído e enviado ao GY:* Registrado no gatilho de destruição `0xC04` da tabela `0x474AF8` -> resolução nativa `0x111328` (`RETURN_TO_GY`) + critério em C [`shiranui_crit_banished_def0`](file:///home/borgarelli/projetos/tagforce-tools/effects_src/shiranui_extra.c#L36) na tabela `0x485AE0`.
    - Suporte a injeção de ponteiros C em listas nativas adicionado em [`tagforce/effects.py:EnginePatch.add_to_list`](file:///home/borgarelli/projetos/tagforce-tools/tagforce/effects.py#L76) (`c_words`).
    - Compilação validada gerando a ISO `/home/borgarelli/Downloads/TFSP_Card_Editor/TFSP_efeitos_shiranui.iso` com código de retorno 0 e todas as 21 cartas ativas.
- **Exatamente ONDE a execução parou:**
  - **Arquivos ativos de edição:** [`tagforce/shiranui.py`](file:///home/borgarelli/projetos/tagforce-tools/tagforce/shiranui.py) (linha ~120 em diante) e [`effects_src/shiranui_extra.c`](file:///home/borgarelli/projetos/tagforce-tools/effects_src/shiranui_extra.c).
  - **Próxima carta exata a ser trabalhada:** **`3536` Shiranui Sunsaga** (Grupo 2):
    1. *Efeito 1 (Special Summon):* Criar linha no `DISPATCH` tipo 1. Custo/Seleção: função C que seleciona Monstros Sincro Zumbi banidos ou no GY e os devolve ao Extra Deck (`0x063990`), armazenando a contagem de cartas devolvidas. Resolução: destrói cartas do oponente até a quantidade devolvida (reaproveitando tratador `0x0F10C8` ou rotina em C chamando `tf_destroy`).
    2. *Efeito 2 (Proteção Contínua):* Interceptação da rotina de destruição de monstros em campo (se monstro Zumbi for destruído e houver Shiranui no GY, perguntar e banir Shiranui do GY em substituição).
- **Próximas cartas na sequência imediata:**
  1. `3488` **Shiranui Swordmaster** (GY): Hook em `0x4DAD00` (ativador de efeito manual no cemitério) para retornar `1`. Configurar Linha 0 do `DISPATCH` tipo 2 com `0x0F704C` + flag `0x1E15` ("banir quando sair do campo") e adicionar `(3488, 0x20)` na tabela de seleção de linhas `0x48E8A0`.
  2. `3530` **Shiranui Spectralsword** (GY): Hook em `0x4DAD00`, banir a si + 1 Zumbi não-Regulador do GY e Invocar Sincro do Extra Deck cuja soma seja igual aos níveis.
  3. `3541` **Shiranui Spectralsword Shade** (Campo): Linha tipo 3, tributar a si e Invocar 2 Zumbis banidos com DEF 0 em Defesa.
  4. `3529` **Shiranui Samurai** (Campo Rápido): Linha tipo 3, banir 1 Zumbi do GY como custo, +600 ATK e banir monstros que batalharem.
  5. `3534` **Squiresaga** e `3535` **Samuraisaga** (Campo).
  6. **Grupo 4:** Restrições de Matéria Sincro e as 7 Magias/Armadilhas (`3487`, `3527`, `3531`, `3532`, `3538`, `3539`, `3540`).

---

## 1.2. A Transição para a Automação Completa de Adição de Cartas (Não-Link)

A conclusão de todas as cartas do **Tópico 1 (Shiranui)** é exatamente o divisor de águas que permite transformar o projeto em um **importador 100% automático para qualquer carta nova que não seja Link**.

### 1.2.1. Por que a conclusão dos Shiranui viabiliza a automação total?
O motor `rel_DuelEng.prx` opera por tabelas de despacho indexadas (`DISPATCH` tipo 0 a 3) e pela tabela de critérios (`0x485AE0`). Não existe "código exclusivo" para cartas comuns: a Konami implementou o motor usando **blocos atômicos reutilizáveis**.

A família Shiranui foi o laboratório perfeito porque cobre **100% dos blocos atômicos de efeito** da era clássica até Pêndulo:
- Invocação da mão, do Deck, do Cemitério e da zona de banimento.
- Buscas do Deck para a mão (`Searchers`).
- Custos de tributar monstros do campo e banir do Cemitério.
- Gatilhos de Normal Summon, Special Summon, Matéria Sincro, Destruição e Banimento.
- Ativação manual no Cemitério (Graveyard Ignition `0x4DAD00`).
- Efeitos Rápidos e de Ignição no Campo.
- Modificação dinâmica de ATK/DEF e marcadores contínuos (`0x1E15` banir ao sair do campo, `tf_check_battle_destroy` imunidade de batalha).
- Todas as categorias de Magias (Normais, Rápidas, Contínuas, Campo) e Armadilhas (Normais, Contínuas).

Uma vez que cada um desses blocos esteja catalogado e com ponteiros verificados na prática, **nenhuma carta não-Link precisará de engenharia reversa manual**: qualquer carta nova é apenas uma recombinação desses mesmos blocos.

### 1.2.2. A Arquitetura da Ferramenta de Importação Automática
A ferramenta definitiva terá um comando simples por carta ou por Deck `.ydk`:
```bash
python3 -m tagforce import-deck ~/Downloads/ProjectIgnis/deck/Despian-Dark-lord.ydk
# ou
python3 -m tagforce add-card "Aluber the Jester of Despia"
```

O fluxo automático executa em 4 estágios:

```mermaid
flowchart TD
    A["Entrada: Passcode ou Deck .ydk do EDOPro"] --> B["1. Metadados & Texturas (Automático)"]
    B -->|Banco CARD_*.bin + Atlas DXT1 nos .cip| C["2. Parser de Efeitos do EDOPro"]
    C -->|Decompõe em Gatilho, Custo, Alvo e Ação| D["3. AutoEffectMatcher (Catálogo de Blocos)"]
    D -->|Mapeia tratadores nativos do motor| E["4. Montagem da PRX e ISO"]
    E --> F["ISO Pronta com Cartas 100% Funcionais"]
```

1. **Estágio 1 — Dados e Texturas (`tagforce/newcards.py` + `tagforce/images.py`):** *(Já 100% pronto hoje)*
   - Lê os registros no `cards.cdb` do EDOPro (nome, descrição, tipo, atributo, ATK/DEF, escala de pêndulo, nível/rank).
   - Aloca IDs livres limpos (`3487..11657`).
   - Baixa a arte da API do YGOPRODeck e gera as texturas nos 3 pacotes `.cip` (`cardm_j.cip`, `cardh_j.cip`, `cardj256_j.cip`).
   - Insere novos arquétipos em `CARD_Named.bin` e eleva o limite no `EBOOT.BIN`.
2. **Estágio 2 — Decomposição de Efeitos (`tagforce/autoeffect.py`):**
   - Analisa o texto/tags da carta ou os metadados do script Lua do EDOPro:
     - **Momento/Gatilho:** Determina a tabela `DISPATCH` (0 para Magia/Trap, 1 para Gatilho de Invocação no Campo, 2 para Fora do Campo/GY/Banimento, 3 para Ignição/Rápido no Campo).
     - **Ação (Operation):** Identifica a primitiva (Reviver GY, Buscar Deck, Destruir Alvo, Mudar Posição, Modificar ATK).
     - **Custo (Cost):** Identifica se requer tributo, descarte ou banimento.
     - **Condição (Condition):** Detecta restrições como OPT (*Once per turn*) ou controle de cartas.
3. **Estágio 3 — AutoEffectMatcher (Casamento com o Motor):**
   - Associa os slots da linha DISPATCH `[resolve, cost, can_activate, ask_optional, select_target]` com as funções primitivas catalogadas.
   - Gera a entrada correspondente na tabela de critérios `0x485AE0` (definindo o arquétipo em `CARD_Named.bin`, tipo, raça e flags).
4. **Estágio 4 — Build Unificado:**
   - Monta o PRX com o segmento `.tfdata` expandido e reconstrói a ISO final pronta para jogar.

### 1.2.3. Caso de Teste Imediato: O Deck `Despian-Dark-lord.ydk`
Assim que o Tópico 1 for fechado, o importador automático será testado diretamente nas 50 cartas novas do deck `Despian-Dark-lord.ydk` do usuário:
- **`Darklord Contact`:** Magia Normal -> DISPATCH tipo 0 (`0x0F704C` SS do GY em Posição de Defesa) + critério em `0x485AE0` com ID do arquétipo Darklord (`0xEF`).
- **`Aluber the Jester of Despia`:** Monstro de Efeito -> DISPATCH tipo 1 (gatilho de Normal/Special Summon) -> `slot0 = 0x0FCEBC` (busca do Deck) + critério `0x485AE0` apontando para Magias/Armadilhas "Branded".
- **`Banishment of the Darklords`:** Magia Normal -> DISPATCH tipo 0 -> `slot0 = 0x0FCEBC` (busca do Deck) + critério `0x485AE0` apontando para cartas "Darklord".
- **`Branded in Red`:** Magia Rápida -> DISPATCH tipo 0 -> adicionar monstro do GY à mão + efeito de Fusão imediato.

### 1.2.4. Por que os Monstros Link ficam para o Tópico 2?
Cartas normais (Monstros até Pêndulo, Magias e Armadilhas) operam na grade existente de 5 zonas (`0..4`). Monstros Link exigem uma modificação estrutural mais profunda no motor de duelo:
1. Criação das **Extra Monster Zones** (zonas `13` e `14` na matriz `DAT_00557BD4`).
2. Novo tipo `TYPE_LINK` no `CARD_Prop` (sem nível, sem valor de DEF, imune a posição de defesa).
3. Armazenamento e cálculo de **Link Arrows** (8 direções) e **Link Rating**.

Portanto, a automação total de **todas as cartas não-Link** é a consequência direta e imediata da conclusão do Tópico 1. O suporte a Links virá em seguida como a expansão de nova era no Tópico 2!

---

## 5. Roteiro Passo a Passo para Continuação

### Passo 1: Finalizar o Grupo 2 (`Shiranui Sunsaga` `3536`)
1. **Invocação Especial de Sunsaga:**
   - Na tabela tipo 1 (`DISPATCH` tipo 1), criar linha para `3536`.
   - Custo/Alvo: Função C que abre diálogo de seleção de Monstros Sincro Zumbi no GY ou banidos e os retorna ao Extra Deck (`FUN_00063990`).
   - Resolução: Destruir cartas do oponente até a contagem retornada (`0x0F10C8` ou rotina em C chamando `tf_destroy`).
2. **Proteção de Substituição de Destruição:**
   - Interceptar a checagem geral de destruição em campo (semelhante ao hook de batalha de Smith em `0x1B00DC` ou o hook de efeito de destruição). Se o monstro destruído for Zumbi do jogador e houver Shiranui no GY, oferecer a pergunta opcional e banir o Shiranui do GY em vez de destruir.

### Passo 2: Implementar os Efeitos de Ignição no Cemitério (`3488` e `3530`)
1. **Hook no Ativador de GY (`FUN_004dad00` / `0x4DAD00`):**
   - Em `rel_DuelEng.prx`, `FUN_001bf95c` chama `0x4DAD00(card_id)` para checar se uma carta no cemitério tem efeito de ativação manual.
   - Interceptar `0x4DAD00`: se `card_id == 3488` ou `card_id == 3530`, retornar `1`.
2. **`3488` Shiranui Swordmaster no GY:**
   - Linha 0 no `DISPATCH` tipo 2: resolução `0x0F704C` (invoca por Invocação-Especial) + aplicar flag `0x1E15` ("banir quando sair do campo").
   - Condição `can_activate`: `FUN_000c2c38(ctx, p2) && FUN_0002acc8(ctx[1], 231) >= 2` (controla 2 ou mais Shiranui).
   - Adicionar `(3488, 0x20)` na tabela de seleção de linhas `0x48E8A0` para manter o efeito de banimento na Linha 1 e o efeito de GY na Linha 0.
3. **`3530` Shiranui Spectralsword no GY:**
   - Implementar a rotina em C que seleciona 1 Zumbi não-Regulador no GY, calcula `nivel = 2 + nivel_alvo`, bane ambos do GY e Invoca por Invocação-Especial 1 Sincro Zumbi do Extra Deck correspondente ao nível.

### Passo 3: Implementar os Efeitos de Campo Restantes do Grupo 3
1. **`3541` Spectralsword Shade:**
   - Linha no `DISPATCH` tipo 3 clonada de `7568` (`Lonefire Blossom`), tributa a si mesma e invoca 2 Zumbis banidos com DEF 0 em Defesa.
2. **`3529` Samurai (Efeito Rápido):**
   - Linha no `DISPATCH` tipo 3 ativável durante a Damage Step ou turno de qualquer duelista, banindo 1 Zumbi do GY como custo e aplicando +600 ATK e o marcador de banir monstros batalhados.
3. **`3534` Squiresaga e `3535` Samuraisaga:**
   - Implementar as opções modais e retornos de monstros banidos ao Deck.

### Passo 4: Implementar o Grupo 4 (Magias e Armadilhas)
- Para cada carta (`3487`, `3527`, `3531`, `3532`, `3538`, `3539`, `3540`), clonar doadores do `DISPATCH` tipo 0 e ajustar critérios em `0x485AE0`.

---

## 6. Comandos e Ferramentas Prontas para Uso

### Como Compilar a ISO com as Novas Cartas e Efeitos
No diretório `/home/borgarelli/projetos/tagforce-tools`:
```bash
python3 -c "
from tagforce.shiranui import build_iso
ISO_SRC = '/home/borgarelli/Downloads/TFSP_Card_Editor/Yu-Gi-Oh! ARC-V TFSP New_Cards.iso'
ISO_DST = '/home/borgarelli/Downloads/TFSP_Card_Editor/TFSP_efeitos_shiranui.iso'
report, log, mode = build_iso(ISO_SRC, ISO_DST)
print('Compilação concluída com sucesso:', mode)
for k, v in log.items():
    print(f'  {k}: {v}')
"
```

### Como Inspecionar Doadores e Tabelas
- **Buscar cartas por texto e perfil de efeitos:**
  ```bash
  python3 tools/donors.py "palavra1" "palavra2"
  ```
- **Inspecionar critérios de uma carta:**
  ```bash
  python3 scratch/crit.py <card_id>
  ```
- **Inspecionar quais cartas usam determinada função de efeito:**
  ```bash
  python3 scratch/crit.py users <endereco_hex> [slot_opcional]
  ```

### Como Validar no PPSSPP via Memória
- Com o PPSSPP aberto com a ISO gerada e o debugger na porta `45695`:
  ```bash
  python3 tools/zones.py
  ```
  *(Exibe as cartas presentes em cada zona: mão, campo, cemitério e banimento sem necessidade de navegar pelo menu do jogo).*

---

## 7. A Visão Final: Ferramenta Universal e Automática de Importação do EDOPro

O objetivo maior deste projeto transcende a implementação de arquétipos pontuais: **construir uma ferramenta universal e 100% automatizada** onde, futuramente, o usuário apenas seleciona ou digita o nome de **qualquer carta do EDOPro** e ela é incorporada de forma totalmente nativa, com dados, imagens de alta resolução, arquétipos e todos os efeitos funcionando perfeitamente como se fizesse parte do jogo original desde o lançamento.

### Por que isso é totalmente viável?

O motor de duelo do Tag Force Special (`rel_DuelEng.prx`) e o core do EDOPro/ProjectIgnis compartilham exatamente **a mesma filosofia arquitetural orientada a componentes atômicos**:

| Conceito no EDOPro (Scripts Lua / CDB) | Correspondente Nativo no TFSP (`rel_DuelEng.prx`) |
|---|---|
| `EFFECT_TYPE_ACTIVATE` (Magias e Armadilhas) | Tabela `DISPATCH` Tipo 0 (`0x48EBB0`) |
| `EFFECT_TYPE_TRIGGER_O/F` (Ao ser Invocado no campo) | Tabela `DISPATCH` Tipo 1 (`0x4998DC`) |
| `EFFECT_TYPE_TRIGGER_O/F` (Fora de campo, GY, banido, destruído) | Tabela `DISPATCH` Tipo 2 (`0x4A5D30`) |
| `EFFECT_TYPE_IGNITION` / `EFFECT_TYPE_QUICK_O` (Campo) | Tabela `DISPATCH` Tipo 3 (`0x4ADD60`) |
| `Operation` (execução do efeito: SS, destruir, buscar, comprar) | `slot0` (Resolução / `resolve`) |
| `Cost` (tributar, banir, descartar, pagar LP) | `slot1` (Custo / seleção na ativação) |
| `Condition` (condição de ativação do efeito) | `slot2` (`can_activate`) |
| `EFFECT_FLAG_CARD_TARGET` (se alveja cartas) | `slot4` (Seletor de alvos da UI) |
| Filtros de Alvo (`Card.IsRace`, `Card.IsSetCard`, Nível, etc.) | Tabela de Critérios `0x485AE0` (Flags + Parâmetro de Arquétipo) |

### Os Três Pilares da Ferramenta Universal:

1. **Pilar de Dados, IDs e Texturas (100% Automatizado):**
   - Importa atributos, tipo, ATK/DEF, texto e passcodes do `cards.cdb`.
   - Baixa a arte automaticamente em alta resolução via API do YGOPRODeck.
   - Gera o atlas DXT1 nos 3 pacotes `.cip` e expande os IDs livres (`3487..11657`).
   - Expande os limites de arquétipo no `CARD_Named.bin` e `EBOOT.BIN`.
2. **Pilar do Catálogo de Ações Primitivas (Em consolidação com os Shiranui):**
   - Catálogo de funções atômicas já mapeadas no motor:
     - `REVIVE_GY`: Invocar do Cemitério.
     - `SEARCH_DECK`: Buscar do Deck para a Mão.
     - `SPECIAL_DECK`: Invocar do Deck.
     - `BANISH_GY_COST`: Banir do GY como custo.
     - `DESTROY_TARGET`: Destruir carta alvejada.
     - `MOD_ATK`: Modificação de ATK/DEF (estática ou dinâmica).
     - `CHANGE_POS`: Mudar posição de batalha.
3. **Pilar do Tradutor Automático de Efeitos:**
   - Analisa o texto/tags da carta do EDOPro (ou a árvore sintática do seu script Lua).
   - Casa os blocos `Cost -> Target -> Operation` com o catálogo de ações primitivas.
   - Monta automaticamente a linha da tabela DISPATCH e o registro em `0x485AE0`.
   - Adiciona hooks apenas se a carta possuir mecânicas que exigem gatilhos personalizados fora do padrão.

> **O papel da família Shiranui:** O trabalho atual com os **Shiranui** funciona como a **matriz de validação definitiva** desse ecossistema, pois cobre praticamente todas as classes de efeito possíveis no jogo: gatilhos de banimento, buscas, invocações de todas as zonas, efeitos de matéria Sincro, tokens dedicados, alteração de ATK dinâmica, proteção contínua e ativações no cemitério. Concluída essa matriz, qualquer carta futura do EDOPro poderá ser traduzida e adicionada de forma automática!

---

## 8. Próximos Passos Futuros: Adicionando Links, Nova Zona Adicional de Monstros (EMZ) e Cartas Link no Extra Deck

Após a conclusão da família Shiranui e consolidação da ferramenta 100% automática de importação de cartas do EDOPro, o próximo grande marco de evolução técnica do projeto será implementar a mecânica da **Era Link (Master Rule 4 / Revisão de 2020)** no *Tag Force Special*.

### 8.1. O Modelo do Campo: EDOPro vs Tag Force Special

No EDOPro/ProjectIgnis, o layout moderno de zonas de campo possui:
- **Zonas Principais de Monstros:** índices `0..4` (Main Monster Zones - MMZ).
- **Extra Monster Zones (EMZ):** índices `5` e `6`, posicionadas entre os dois duelistas. Qualquer jogador pode ocupar uma das zonas ao invocar um monstro do Extra Deck (ou ambas em caso de Extra Link).

No TFSP (`rel_DuelEng.prx`):
- O campo é estruturado em uma matriz indexada por jogador (`0..1`) e zona (`0..12`):
  - `0..4`: Zonas de Monstros Principais.
  - `5..9`: Zonas de Magias e Armadilhas.
  - `10`: Zona de Magia de Campo.
  - `11..12`: Zonas de Pêndulo (adicionadas nativamente no ARC-V).
- **Roteiro de Implementação das Novas Zonas:**
  1. Expandir a matriz de zonas `DAT_00557BD4` (e tabelas correlatas de campo) para incluir as zonas `13` e `14` representando as Extra Monster Zones compartilhadas.
  2. Atualizar as rotinas de navegação de cursor e seleção de alvos da interface (`FUN_0001b060`, `FUN_001b8cdc`, etc.) para reconhecer as novas zonas de monstro.
  3. Ajustar os vértices/modelos 3D do tapete de duelo do PSP para exibir visualmente as duas caixas de Extra Monster Zone no centro da mesa.

### 8.2. O Tipo de Carta "Monstro Link" no Motor

Para incorporar Monstros Link nativamente:
1. **Banco de Dados (`CARD_Prop` / `CARD_Genre`):**
   - Definir a flag de tipo `TYPE_LINK` (bit exclusivo no `CARD_Prop`).
   - Monstros Link **não possuem Nível nem Nível/Rank**: o campo de Nível passa a armazenar o **Link Rating** (Link-1, Link-2, Link-3, Link-4, etc.).
   - Monstros Link **não possuem DEF e não podem existir em Posição de Defesa**: imunes a efeitos de virar para baixo (*Book of Moon*, etc.) e tratados como sem valor de DEF nas rotinas de cálculo.
2. **Setas de Link (Link Arrows):**
   - No EDOPro, as setas são armazenadas em uma bitmask de 8 direções:
     - `0x001`: Baixo-Esquerda (`Bottom-Left`)
     - `0x002`: Baixo (`Bottom`)
     - `0x004`: Baixo-Direita (`Bottom-Right`)
     - `0x008`: Esquerda (`Left`)
     - `0x020`: Direita (`Right`)
     - `0x040`: Cima-Esquerda (`Top-Left`)
     - `0x080`: Cima (`Top`)
     - `0x100`: Cima-Direita (`Top-Right`)
   - No TFSP, alocar a máscara de setas nos bytes reservados/não utilizados do registro da carta (`CARD_Prop`).
3. **Mecânica de Invocação-Link no Extra Deck:**
   - Adicionar tratador de Invocação-Link: monstros enviados do campo ao GY como matéria cujo número de matérias ou soma de Link Ratings corresponda ao requisito da carta.
   - Restrição de Invocação inicial: monstro Link vindo do Extra Deck só pode entrar na Extra Monster Zone desocupada ou em uma Main Monster Zone para a qual uma Seta de Link aponte ("Linked Zone").

### 8.3. Renderização Gráfica e Atlas nos `.cip`
- Criar a moldura azul-escuro hexagonal característica de Monstro Link (`frame_link`) no gerador de texturas DXT1 de [`tagforce/images.py`](file:///home/borgarelli/projetos/tagforce-tools/tagforce/images.py).
- Renderizar os 8 marcadores de setas (vermelhos quando ativos, translúcidos quando inativos) nos cantos e lados da imagem do monstro no atlas do `cardh_j.cip` e `cardm_j.cip`.

---

> **Aviso Importante para os Próximos Agentes:**
> Mantenha sempre a integridade dos arquivos originais e a consistência dos ponteiros de realocação do MIPS. Todas as funções C adicionadas devem seguir rigorosamente o padrão sem uso de `.data` / `.rodata` inicializado separadamente (apenas literais inline em `.text`), respeitando o linker em [`tagforce/ccode.py`](file:///home/borgarelli/projetos/tagforce-tools/tagforce/ccode.py).

