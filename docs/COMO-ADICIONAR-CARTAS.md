# Como adicionar cartas novas ao Tag Force Special (a partir do EDOPro)

Processo validado no jogo em 2026-10-20 com as 20 Shiranui. Tudo roda em Linux, sem as ferramentas Windows.

> **Consulte também:**
> - [`docs/PROGRESSO-E-PROXIMOS-PASSOS.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/PROGRESSO-E-PROXIMOS-PASSOS.md): Guia mestre de status e implementação de efeitos com engenharia reversa detalhada.
> - [`docs/api-motor.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/api-motor.md): Estrutura do `ushort *ctx` e tabelas de efeitos.
> - [`docs/motor-de-efeitos.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/motor-de-efeitos.md): Infraestrutura do patcher MIPS e segmento `.tfdata`.

## 📑 Tabela de Índices de Documentação

| Ação Desejada | Documento de Referência |
|---|---|
| Adicionar dados de cartas, passcodes, IDs livres e texturas CIP | **(Este documento)** [`docs/COMO-ADICIONAR-CARTAS.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/COMO-ADICIONAR-CARTAS.md) |
| Entender o padrão de replicação de efeitos, status atual e próximos passos | [`docs/PROGRESSO-E-PROXIMOS-PASSOS.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/PROGRESSO-E-PROXIMOS-PASSOS.md) |
| Consultar variáveis internas do motor, rotinas e convenções de chamada | [`docs/api-motor.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/api-motor.md) |
| Detalhes da injeção binária no `rel_DuelEng.prx` (segmentos, relocações) | [`docs/motor-de-efeitos.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/motor-de-efeitos.md) |
| Histórico das ferramentas antigas e engenharia reversa do TFS | [`docs/engenharia-reversa-tfsp.md`](file:///home/borgarelli/projetos/tagforce-tools/docs/engenharia-reversa-tfsp.md) |

## Pré-requisitos

| Item | Onde |
|---|---|
| ISO base | `~/Downloads/TFSP_Card_Editor/Yu-Gi-Oh! ARC-V TFSP New_Cards.iso` (nunca é alterada) |
| Banco do EDOPro | `~/Downloads/ProjectIgnis/expansions/cards.cdb` |
| Ferramenta | `~/projetos/tagforce-tools` (Python 3, só stdlib + Pillow + numpy) |
| Artes | baixadas automaticamente de `images.ygoprodeck.com` pelo passcode do EDOPro (cache em `cache/art` e `cache/full`) |
| Teste | PPSSPP (flatpak `--user`, som desligado, debugger na porta 45695) |

## 1. Gerar a ISO com cartas novas (dados + imagens)

```python
from tagforce.newcards import build_new_cards
build_new_cards(ISO_BASE, ISO_SAIDA, CARDS_CDB, "Shiranui")   # termo de busca no nome
```

O que acontece:
- **IDs:** usa só os IDs livres e "limpos" da faixa 3459–11657 (`re/ghidra/free_ids_clean.json`, 817 disponíveis), sem colidir com nenhuma referência no motor. Não sacrifica carta nenhuma.
- **Dados:** registro novo em `CARD_Prop/Genre/Indx/Name/Desc/IntID/Sort/Sort2/Pack` (índice 7255 em diante), texto do EDOPro e arquétipo novo no `CARD_Named`. Fica de fora quem é Link ou Token.
- **Coleção no save:** cabe na área livre logo após o vetor de coleção (testado).
- **Imagens:** gravadas nos 3 pacotes `.cip`, cada carta nova com slot próprio no fim do arquivo.

## 2. Formato das imagens — **NÃO MUDAR** (medido no jogo)

### Carta grande (`cardh_j.cip`) — GIM 128×64 DXT1, slot de 4.096 bytes
- O cabeçalho vai até `0x80`, e **os bytes `0x70`–`0x80` (`40 00 00 00` + zeros) não podem ser sobrescritos**. Os pixels DXT1 começam em `0x80` (ordem PSP: índices, cor0, cor1).
- A arte tem **80×80** pixels e é montada a partir de 7 retângulos do atlas (`tagforce/images.py`, `ART_RECTS`). Este mapa foi medido com um padrão de cores no jogo (`docs/evidencias/mapa-cores-atlas.png`):

| arte (x0,y0,x1,y1) | atlas (x,y) |
|---|---|
| 0,0,80,60 | 0,0 |
| 0,60,48,68 | 80,0 |
| 0,68,48,76 | 80,8 |
| 0,76,48,80 | 80,16 |
| 48,60,80,64 | 80,20 |
| 48,64,80,72 | 80,24 |
| 48,72,80,80 | 80,32 |

- O resto do atlas (barra do nome) vem da mediana das cartas do mesmo tipo de moldura (`frame_median`). Moldura, estrelas, atributo e ATK/DEF são desenhados pelo próprio jogo.

### Álbum (`cardj256_j.cip`) — JPEG 256×256
Os primeiros 0xA0 bytes do slot são substituídos em tempo de execução pelo cabeçalho JPEG do EBOOT (XOR 0x5C). O corpo é cifrado com `x=(x*0xC6A1+0xD0F)>>1`, chave `x>>2`, e a semente BE fica em `0x9E`. Usa as tabelas de quantização da Konami (`re/konami_jpeg_header.bin`).

### Miniatura (`cardm_j.cip`) — DXT1 64×64 da carta inteira

### Erros já cometidos (não repetir)
1. Gravar pixels a partir de `0x40` ou `0x70`: embaralha a imagem.
2. Supor janela de arte de 84×84: deixa faixas cinza embaixo.
3. Mapear o atlas por correlação com o álbum: sobram buracos. O mapa certo é o medido pelo padrão de cores.

## 3. Efeitos

| Caminho | Quando usar | Como |
|---|---|---|
| **Clonar a lógica de uma carta do jogo** com o mesmo mecanismo e ajustar o critério | o efeito existe no jogo com outro alvo/filtro | `effects.clone_card(...)` + editar o registro da tabela `0x485AE0` (`{id, parâmetro=ID/valor do alvo, função de critério, flags}`) |
| Rotina nova em C | efeito inexistente no jogo | `effects_src/*.c` → `compile_c` → `patch.add_c` + `patch.add_effect(2, id, "nome_da_função", 0, 0, ASK_OPTIONAL, 0)` |
| Gatilho que o jogo decide por switch de ID | "se esta carta for banida" etc. | gancho em C que envolve a função do motor e enfileira o gatilho (`patch.hook_calls(endereço, "função_c")`) |

### Exemplo validado: Shiranui Squire (2026-10-20)
"Quando for Invocado por Invocação-Normal: Invoque por Invocação-Especial 1 Shiranui Spectralsword da mão ou Deck".
- Base: Tour Guide From the Underworld (mesmo gatilho e mesma estrutura de invocação), clonada com `clone_card(eng, patch, listas, 9702, ID_SQUIRE)`.
- Critério trocado na tabela `0x485AE0` para `{ID_SQUIRE, ID_SPECTRALSWORD, 0x18BD3C, 0x2}`, a função de "invocar carta de nome X" usada pelo Cat Girl.
- Resultado no jogo: pergunta "Ativar o efeito de Shiranui Squire?" → lista só com Spectralswords → Invocação-Especial. Prints em `docs/evidencias/squire-efeito-*.png`.

### Exemplo validado: Squire "se for banida: compre 1, depois descarte 1" (2026-10-21)
- Resolução em C: `effects_src/shiranui_squire.c` (máquina de estados `tf_state`: comprar → abrir lote → descartar → fechar lote).
- Gatilho: o banimento passa por `FUN_00060b74`, que só dispara para IDs fixos no código. `effects_src/hook_banish.c` envolve essa função (5 chamadas redirecionadas) e, para os IDs em `TF_BANISH_CASES`, chama `FUN_0007ec9c(id | 0x40510000 | jogador<<31, uid, extra)`. Para outra carta com o mesmo gatilho, basta acrescentar o ID à lista `banish` em `shiranui.py`.
- **Não** usar a tabela `0x474AF8` com a flag `0x800`: ela dispara quando a carta vai para o **Cemitério**, não quando é banida (erro já cometido).
- Zonas no descritor: `0x10` = Cemitério, `0x11` = banida.
- Resultado no jogo: Foolish Burial manda o Squire ao GY sem prompt; Soul Release o bane → "Ativar o efeito de Shiranui Squire?" → compra 1 → "Descarte da sua mão" → descarta 1.

### Efeitos de "banida" por doadora (2026-10-21)
`shiranui.py` → `BANISHED_DONOR_ROWS`: copia a linha tipo2 de uma carta do jogo com o mesmo efeito, troca o critério para o arquétipo 231 e põe o ID no gancho de banimento.
- **Samurai** (doadora Legendary Six Samurai - Shinai): banido → adiciona 1 Shiranui do GY à mão. Validado.
- **Spiritmaster** (doadora D.D. Destroyer): banido → destrói 1 carta com a face para cima do oponente. Validado.
- **Solitaire**: banida → Invoca 1 Shiranui banido, exceto ela mesma. Validado. Linha `(0xF6C5C, 0, 0xC2FF8, ASK, 0x1719B8)` (estrutura do E-HERO Voltic) + critério `(231, 0x18973C, 0x10022)`.
  - Erro cometido: copiar a linha do Sizerrs. A condição `0xC418C` exige que a carta esteja na tabela `0x47C668`, e o slot 4 `0xA999C` é um custo ("banir este card do GY"). Ao escolher a doadora, conferir se a linha é do efeito certo e se slot 3/slot 4 não dependem de uma tabela por ID.
- **Limite de arquétipo do EBOOT:** a instrução `slti a1, 0xE7` em `0x1B9CC` descartava o grupo 231. `tagforce/eboot.py` sobe o limite para 0x200. Sem isso, todo filtro "Shiranui" volta vazio.
- Ferramentas: `tools/donor_rows.py "regex"` lista as doadoras com linhas e critérios; `tools/zones.py` lê mão, deck e GY.

## 4. Testar no PPSSPP
- Laços de botões rodam em `bash -c` (o zsh não separa `"right 5"` em duas palavras e o botão é perdido).
- O prompt "Checar detalhes do card?" aparece a cada ação do oponente: responder com X (`wait_draw.py` já faz isso).
- Entre um botão e outro, espere uns 5 s (`tap.py`); com intervalos menores o jogo perde o aperto. Validar pela memória (`tools/zones.py`) e não ficar abrindo "Detalhes".
- Emulador lento: usar `tools/tap.py <botão> <nome> [espera]` (um botão, sem esperar confirmação) em vez de enviar vários seguidos.
- `tools/wait_draw.py 300 6 press`: espera a mão chegar a 6 (respondendo prompts do oponente) e troca a mão/deck pelos IDs de teste. Trocar **antes** de abrir menus da mão (o menu fica em cache).
- `tools/hotpatch.py prx_antiga prx_nova`: aplica uma PRX nova na memória do duelo em andamento (ignora marcadores de JIT `0x68…`).
- `tools/stable.py <botão> <nome>`: um botão por vez (aperto de 15 quadros) + captura estável. **Círculo confirma, X cancela.**
- Deck de teste: escrever 40 IDs `u16` no save em memória, em `bloco + 0x299D0` (Deck Inicial 1), com `bloco = 0x08804000 + 0x2EE910 + slot*4`.
- Registro de eventos de efeito com parada automática: `tools/log_events.py` (para no fim do duelo ou depois de 90 s sem eventos).
