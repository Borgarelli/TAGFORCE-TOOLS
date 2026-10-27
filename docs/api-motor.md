# API do motor de duelo (rel_DuelEng.prx) — em levantamento

Endereços são vaddr do PRX carregado na base 0. Legenda: **[obs]** lido no pseudocódigo · **[inf]** inferido · **[?]** hipótese.

## Estrutura de tabelas de efeito [obs]

Formato: `u32 n` seguido de `n` registros de 24 bytes `{u32 id, u32 slot1..slot5}`. As tabelas ficam encostadas umas nas outras. As três primeiras linhas, com `id = 3000`, são o efeito padrão por categoria (`FUN_004dab10(id)` retorna 2, 3 ou 6).

O despachante `FUN_001a90c4(ctx)` escolhe a tabela pelo tipo de efeito `ctx[4]`:

| ctx[4] | tabela | linhas | exemplos |
|---|---|---|---|
| 0 | `0x48EBB0` | 1847 | Pot of Greed, Dark Hole, Monster Reborn, MST, Foolish Burial, Call of the Haunted, Bottomless Trap Hole |
| 1 | `0x4998DC` | 2094 | ? |
| 2 | `0x4A5D30` (ou a do tipo 0 se `ctx[3]==0x26`) | 1354 | Sangan, Axe of Despair |
| 3 | `0x4ADD60`, ou `0x4ADC24` se `ctx[2]` ∈ {10,11} | 1554 / 13 | ? |

Uma carta pode ter várias linhas (vários efeitos); `FUN_001a85ec(ctx)` escolhe o índice.

Papel dos slots (tipo 0) **[inf]**:
- slot1 = **resolução**;
- slot2 = **filtro de alvo/afetados** (`f(ctx, jogador, zona) → bool`);
- slot3 = **condição de ativação** (`0xC3190`, "deck tem N cartas", é comum a todas as cartas de compra);
- slot5 = seleção de alvo (Monster Reborn, MST, Book of Moon, Call of the Haunted, Bottomless).

## Contexto do efeito `ushort *ctx` [obs/inf]

| campo | significado |
|---|---|
| `ctx[0]` | ID da carta |
| `ctx[1]` | jogador que controla (0/1) |
| `ctx[2]` | zona/índice da carta |
| `ctx[1] ^ ctx[5]` | jogador "afetado" (usado em compra/LP) |
| `ctx[3]`, `ctx[4]` | tipo/subtipo de efeito |
| `ctx[0xB]` | ID esperado (checagem de que a carta ainda está na zona) |
| `ctx+0x30` (u32) | argumento extra |

## Estado do duelo [inf]

- `DAT_00557BA0[jogador*0x362]`: contagem (mão?).
- `DAT_00557BD4[jogador*0x362 + zona*6]`: u32 da carta na zona; bits 22..29 = id interno ×½ (`>>0x16)*2 - bit`).
- `DAT_00557BE8[...]`: flags da carta na zona (`0x400` = ?).
- `DAT_00556F3C`: passo atual da máquina de estados do efeito em resolução.

## Primitivas [obs]

| função | o que faz |
|---|---|
| `FUN_000f48c4(ctx)` | parâmetro numérico da carta: busca `{u16 id, s16 valor}` na tabela `0x47FF0C` (269 reg.) ou casos especiais por ID |
| `FUN_0007c7a8(jog, n)` | comprar n (→ `FUN_0007bb14(jog,n,1,0)`) |
| `FUN_00077714(ctx, jog, n)` | dano de n |
| `FUN_000775c4(ctx, jog, n)` | recuperar n |
| `FUN_000f1ae4(ctx, int[2])` | deltas de LP por jogador para a carta |
| `FUN_0006ee4c(ctx, x)` | aplica ação (destruir) a tudo que passa no filtro do slot2 |
| `FUN_000f0cc8(ctx, a, b)` | Special Summon (Monster Reborn: `(1, 2)`) |
| `FUN_000f920c(ctx)` | buscar carta do deck para a mão (Sangan, Reinforcement), com filtro por ID |

## Rotinas reaproveitáveis (efeito ← rotina de resolução)

- Comprar N: `0xF4E50` (+ slot3 `0xC3190`) + linha `{id, N}` na tabela de parâmetros.
- Ganhar/perder LP: `0xF4410` (Dian Keto, Hinotama).
- Destruir todos que passam no filtro: `0xF1198` + filtro no slot2 (`0x98EBC` Dark Hole, `0x88EF4` Raigeki).
- Buscar no deck: `0xF920C`.
- Special Summon do cemitério: `0x1069FC`/`0xF10BC`.

## Imports

`rel_DuelEng` importa 1.740 funções de `libehsys_rel`, exportadas pelo `EBOOT.BIN` (módulo `modehsys`). Mapa stub→EBOOT em `re/ghidra/stubmap.txt`. Ex.: `0x4DABA8` (busca u16 em lista) → EBOOT `0x4AE8C`.

## Efeitos próprios — andamento (2026-10-19)

### Toolchain
- Zig 0.17.0 em `~/tools/zig-x86_64-linux-0.17.0` (checksum verificado). Compilação de efeitos em C:
  `zig cc -target mipsel-freestanding-none -mcpu=mips2 -O2 -fno-pic -mno-abicalls -G0 -g0 -fno-asynchronous-unwind-tables -fno-unwind-tables -ffreestanding -fno-builtin -c x.c`
  → MIPS II, chamadas externas como `jal` com relocação `R_MIPS_26` (traduzível para PRX: ofsbase = segmento do nosso código, addrbase 0).
- Convenção: o jogo usa EABI; até 4 argumentos é igual ao o32 do clang (a0–a3, retorno v0). Mais de 4 argumentos exige ponte.
- Desmontagem para conferência: `capstone` (pip --user).

### Estrutura de um efeito com gatilho (tabela tipo 2) [obs]
| slot | papel | exemplos |
|---|---|---|
| 1 | resolução | `0xF10C8` destruir alvo (genérico), `0xF920C` buscar no deck, `0xF4410` LP |
| 2 | filtro de alvo `f(ctx, jogador, zona)` | `0x99A4C` |
| 3 | condição de ativação | `0xC418C`, `0xC377C`, `0xC20C4` |
| 4 | **pergunta "ativar?" (efeito opcional)** — máquina de estados com mensagens `0xFA/0x148/0x149` | `0xA924C`, `0xA933C`, `0xAE44C`, `0xB1A20` |
| 5 | seleção de alvo — máquina de estados genérica (conta alvos pelo slot 2, mensagem `0x119`, `FUN_001bdf6c(jog, id, 0, filtro)`) | `0x170028` |

Rotinas com `switch` por ID têm caminho padrão para IDs desconhecidos (as cartas novas caem nele).

### Tabela `0x485AE0` = critérios de busca/seleção [inf]
Registros `{u16 id, u16 parâmetro (ex.: 0x5DC = ATK ≤ 1500), u32 função, u32 flags}`. A função (ex.: `0x183650`, usada pelo Sangan e pelo Resonance Insect) conta, numa zona do jogador, as cartas que atendem aos flags (tipo/atributo/raça). É usada pelas buscas e pela IA.

### Gatilho "quando esta carta é banida" — resolvido (2026-10-21)
Banir = `FUN_00060b74(jogador, uint *desc, flags, p4)`, chamada por `FUN_00060e14` (Soul Release etc.) e mais 3 pontos. Para IDs fixos (switch) ela chama `FUN_0007ec9c(bit31=desc.bit14 | id | 0x40510000, uid, extra)`, onde `extra = uid | jogador<<9 | 0x4000 | ((flags&1)^jogador)<<20 | 0x2200000 (| 0x10000000 se p4)`. Gancho próprio: `effects_src/hook_banish.c`. `FUN_00078ec0` é o equivalente para "enviada ao Cemitério" (zona 0x10).

Notas antigas:
As cartas do jogo com esse gatilho (D.D. Telepon, Xyz Dimension Splash, Resonance Insect, Eclipse Wyvern, Redox, Great Sorcerer of the Nekroz) aparecem juntas na lista `0x47AF00` (217 itens). Candidata a lista de evento "banida". D.D. Destroyer só aparece em `0x4C3B60`.
Próximo passo: ver com o depurador, no jogo, onde o motor decide disparar o efeito quando uma carta é banida.

### Evento e escolha do efeito (2026-10-19) [obs/inf]
- O descritor de 32 bits que vira o contexto (`FUN_000bd9f4`): bits 0–15 = `ctx[0]` (ID), 16–20 = `ctx[2]` (zona), 21–23 = `ctx[4]` (categoria, que escolhe a tabela), bit 24 = `ctx[5]`, 25–30 = `ctx[3]` (**código do evento**), bit 31 = `ctx[1]` (jogador).
- `FUN_001a85ec(ctx)` escolhe **qual linha** (qual efeito) da carta usar:
  - lista `0x48EAB0` (98): índice = `ctx[0x13]`;
  - lista `0x48EA68` (35): índice 1 se `ctx[3]==2`;
  - lista `0x48EA1C` (37): índice 1 se `ctx[3]==6`;
  - tabela `0x48E8A0` (95 × `{u16 id, s16 código}`): índice 1 se `ctx[3]==código`;
  - senão `switch` por ID.
- Códigos de evento deduzidos pelos textos: 2 = fase de apoio (Timelords), 9 = invocado por Invocação-Especial (Gladiator Beasts), 18 = alvo de ataque/batalha, 6 = fase final/apoio (Venom Swamp, Sinister Serpent), 0 = invocado. **"Banida" ainda não identificado** (confirmar em tempo de execução, registrando `ctx[0]/ctx[3]/ctx[4]` no despachante durante um duelo).
- Lista `0x47AF00` (217) = **"apenas uma vez por turno"**: `FUN_000bde78`, chamada pela pergunta "ativar?", cancela o efeito se já foi usado.
