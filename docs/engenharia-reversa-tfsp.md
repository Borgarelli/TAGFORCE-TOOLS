# Engenharia reversa — ferramentas Tag Force (pasta `~/Downloads/TFSP_Card_Editor`)

Análise estática em 2026-10-19 (REA + objdump; Ghidra não instalado, então sem pseudocódigo).
Legenda: **[obs]** lido direto no binário · **[inf]** inferido do assembly, validar com arquivo real · **[?]** em aberto.

## Inventário

| Arquivo | O que é | SHA-256 (prefixo) |
|---|---|---|
| `TFSP_Card_Editor_V3.1.exe` | Editor de banco de cartas + Art Injector + CIP tool. C++ MinGW/Win32, empacotado com **Enigma Virtual Box** (seções `.enigma1/.enigma2`). Autor: White (Muquifo Plays) | d7e10883 |
| `DLC Card Tool.exe` | Gera DLC "Gift Card" `.YGC` para TF1–TF6/TFS. C++ MinGW/Win32, UI EN/PT-BR | ee13ae9a |
| `EHPTool.exe` | EHP Repacker V2.0: extrai `.ehp` → pasta + `ehp_info.txt`, remonta `*_modded.ehp`. C++ MinGW, **com símbolos** | a74e2ac4 |
| `UMDGen.exe` | UMDGen 2006 (terceiro, montagem de ISO PSP) — fora do escopo | 2137dc29 |
| `GimConverter/` | GimConv da Sony (SDK PSP) + cfg do Rcomage, `gim2png.bat` / `png2gim.bat` (`-pspdxt1`) | — |

O FS virtual do Enigma (offset 0x1A5C00) contém só o GimConv (cfg, exe, GxoTool.dll, msvc*71.dll, `lib/*.dll`) — tamanhos idênticos aos de `GimConverter/GimConv`. **[obs]** O editor chama `gimconv.exe "<in>" -o "<out>"` para preview/conversão.

## Fluxo de uso original (transcrição do vídeo do autor, `~/Downloads/TFSP_Card_Editor/how-touse.md`)

1. **UMDGen** abre a ISO do **Tag Force Special** (JP, EN ou tradução do Junif; a ferramenta só serve para o TFS) e extrai `PSP_GAME/…/duel…/sys…/cardinfo_jpn.ehp` (caminho exato a confirmar na ISO).
2. **EHPTool** "Extrair EHP" → pasta `cardinfo_jpn/` com os `CARD_*.bin` + `ehp_info.txt`.
3. **Editor** dentro dessa pasta → "Load all .bin files" → editar → **Apply Edit** (por carta) → **Save Database**.
4. Artes: extrair da ISO, pasta `cards`, os 3 pacotes (`cardm_j.cip`, `cardh_j.cip`, `cardj256_j.cip`) para a pasta do editor; o editor cria `temp/` com os `.gim` e `.jpg` extraídos.
5. `gim2png.bat` → editar o PNG → `png2gim.bat` (`-pspdxt1`) → "Inject custom art" no slot (cardm = mini, cardh = carta grande). A injeção grava direto no `.cip`, sem Apply/Save.
6. EHPTool "Montar Pasta (Repack)" escolhendo `ehp_info.txt` → `cardinfo_jpn_modded.ehp` → renomear para o nome original (o jogo exige o nome exato).
7. UMDGen: arrastar os `.cip` e o `.ehp` para dentro, "Replace all", salvar como **nova** ISO (nunca sobrescrever a ISO aberta).

Restrições e observações do autor:
- **Não dá para aumentar o número de cartas**: o jogo tem um limite de IDs; para criar uma carta é preciso sobrescrever uma existente.
- Efeitos de carta não são editáveis (são código do jogo). O ganho vem de tipo/nível/atributo/arquétipo: ex. Dark Law → efeito nível 4 + arquétipo "Elemental HERO" passa a ser buscável por Emergency Call.
- Level também é o Rank para Xyz; escalas pendulum vão de 1 a 13.
- "Relation Type" `Treated As`/`Same Name` (ex.: Harpie Lady 1 tratada como Harpie Lady) = `alias` do EDOPro.
- Cartas desativadas pela Konami (arquétipos inteiros) dá para reativar pelo editor.
- A arte grande (`cardh`) sai **fragmentada** no PNG, ou seja, os tiles ficam embaralhados: o nosso conversor precisa desembaralhar ao extrair e reembaralhar ao gravar.
- O atributo é um ícone que o jogo desenha por cima; a arte não precisa trazer o atributo. Arte HD é possível via substituição de texturas do PPSSPP (como o pack em `~/Downloads/NPJH00142`).
- No vídeo, o nome do Dark Law ficou verde depois da edição (o autor "esqueceu algo"): a cor do nome deve vir de algum campo (tipo/frame) que tem de ficar coerente.

## 1. CARD_Prop.bin — atributos numéricos (editor, decode em `0x40A4A0`, encode em `0x40C000`/`0x40CC40`)

Registro de 8 bytes = duas `u32` little-endian `w0`, `w1`. **[obs]**

```
w0  bits  0..13  card id interno (14 bits)
    bits 14..22  ATK / 10 (9 bits)
    bits 23..31  DEF / 10 (9 bits)

w1  bit   0      sempre 1 (exceto o registro 0 vazio)
    bits  1..6   kind (índice do combo "Card Type"): 0 Normal, 1 Effect, 2 Fusion, 3 Fusion/Effect,
                 4 Ritual, 5 Ritual/Effect, 6 Toon, 7 Spirit, 8 Union, 9 Gemini, 10 Token, 13 Spell,
                 14 Trap, 15 Tuner, 16 Tuner/Effect, 17 Synchro, 18 Synchro/Effect, 19 Synchro/Tuner/Effect,
                 20 Dark Tuner, 21 Dark Synchro, 22 Xyz, 23 Xyz/Effect, 24 Flip/Effect, 25 Pendulum,
                 26 Pendulum/Effect, 27 SpSummon/Effect, 28 SpSummon/Toon, 29 SpSummon/Spirit,
                 30 SpSummon/Tuner, 32 Flip/Tuner/Effect
    bits  7..10  atributo: 1 LIGHT, 2 DARK, 3 WATER, 4 FIRE, 5 EARTH, 6 WIND, 7 DIVINE, 8 SPELL, 9 TRAP
    bits 11..14  nível / rank
    bits 16..17 + bit 15 (alto)  ícone de magia/armadilha: 0 Normal, 1 Field, 2 Continuous, 3 Ritual,
                 4 Counter, 5 Equip, 6 Quick-Play
    bits 18..22  raça: 1 Dragon, 2 Zombie, 3 Fiend, 4 Pyro, 5 Sea Serpent, 6 Rock, 7 Machine, 8 Fish,
                 9 Dinosaur, 10 Insect, 11 Beast, 12 Beast-Warrior, 13 Plant, 14 Aqua, 15 Warrior,
                 16 Winged-Beast, 17 Fairy, 18 Spellcaster, 19 Thunder, 20 Reptile, 21 Psychic, 22 Wyrm,
                 23 Divine-Beast, 24 Creator God, 25 (Spell), 26 (Trap)
    bits 23..26  escala pêndulo esquerda/vermelha
    bits 27..31  escala pêndulo direita/azul
ATK/DEF "?" = 0x1FF (aparece como 5110)
```

**Validado contra a ISO `Yu-Gi-Oh! ARC-V TFSP New_Cards.iso` (sha256 6616a4e3…) e o `cards.cdb` do EDOPro:** 6.849 cartas emparelhadas por nome; o encoder `tagforce/edopro.py` reproduz `w0`/`w1` idênticos em **99,58%**. As 29 divergências são específicas do jogo: Dark Synchro/Dark Tuner, armadilhas-monstro, Fortune Fairies e homônimos.

A leitura do editor original (bits 8–10 + bit 7, `level*2+bit11`) é a mesma coisa vista de outro jeito: o editor guarda nos combos valores compostos.

Caso especial **[obs]**: se `Card Type ∈ {0x1B, 0x1D}` e `Level == 8` e raça ∈ {0x65, 0x66, 0x68}, o editor soma 0x100 ao valor de raça antes de selecionar o combo (provável remapeamento de índice). Os valores numéricos de cada item de combo (tabela índice→nome) ainda precisam ser extraídos.

## 2b. Textos e demais tabelas (Ghidra 12.1.4, pseudocódigo em `FUN_0040dd70` load / `FUN_00404d40` save)

Arquivos ↔ papel **[obs]**:

| Arquivo | Layout |
|---|---|
| `CARD_Indx_R.bin` | `N × {u32 off_nome, u32 off_desc_bits}`, na mesma ordem do `CARD_Prop` |
| `CARD_Name_R.bin` | nomes **UTF-16LE terminados em `0x0000`**, lidos em `off_nome` (em bytes) |
| `CARD_Desc_R.bin` | fluxo de bits Huffman; `off_desc_bits` é offset **em bits**, MSB primeiro (`byte = off>>3`, bit inicial `7-(off&7)`) |
| `CARD_Huff_R.bin` | árvore: nós de 6 bytes `{u16 filho0, u16 filho1, u16 caractere}`; filhos são offsets em bytes; raiz = 0; `filho==0` → folha, emite `caractere` (UTF-16) e volta à raiz sem consumir bit; caractere 0 = fim da string |
| `CARD_IntID.bin` | array de `u16` |
| `CARD_Genre.bin` | 8 bytes (bitflags) por carta, paralelo ao `CARD_Prop` |
| `CARD_Same.bin` | registros `{u16 id_filho, u16 id_mae, u16 tipo}` até o EOF |
| `CARD_Named.bin` | cabeçalho `u16 n, u16 m` + tabela de pares `u16` (detalhe a fechar) |
| `DICT_R.bin` | dicionário de trechos; nas descrições aparece como token `$dNNN` |

Save Database **reconstrói a árvore Huffman** a partir de todas as descrições (contagem de frequência + alfabeto-base embutido em `0x4F674C`) e regrava `CARD_Huff_R.bin`. Antes de codificar, o texto passa por: substituição de trechos do dicionário por `$d%03d`, tags `<M…>`, `<NULL>` e quebra de linha `\r`. Ou seja: **nada impede texto novo**, inclusive caracteres que ainda não existem no jogo.

O id usado em todo lugar é o id interno de 14 bits (`w0 & 0x3FFF` do Prop).

## 3b. CIP (Art Injector `FUN_0041aa40`) **[obs/inf]**

```
0x00 u32 magic        ('CPJ\x1A' = 0x1A4A5043 no cardj256; CIP/CPM/CPL nos demais)
0x14 u32 id_min
0x18 u32 ?            (provável id_max)
0x1C u32 tabela       (offset da tabela)
0x20 u32 cap_setores  (capacidade de slot = cap_setores << 11)
tabela + (id - id_min)*8 : {u32 a, u32 b}
  a sem bit 31 → arte em offset a<<11 (setores de 2048 bytes)
  a com bit 31 → (a & 0x7FFFFFFF) aponta para sublista {u32 setor, u32 x} … até 0xFFFFFFFF (artes alternativas)
```

Slot vazio/novo vai para o fim do arquivo ("Offset: EOF"); no CPJ a capacidade é `tamanho - 0xA0`.

## 5b. EHP (EHPTool `ExtractEHP`/`RepackEHP`, com símbolos) **[obs]**

```
0x00 "EHP\x03"
0x04 u32 tamanho_total_do_arquivo
0x08 4 bytes tag   (gravada como 1ª linha do ehp_info.txt e restaurada no repack)
0x0C u32 n
0x10 (n+1) × {u32 off_nome, u32 off_dados}   última entrada zerada
     n × { nome ASCII\0, u32 tamanho }        → pad até múltiplo de 16
     n × dados, cada um com pad até múltiplo de 16
```

`ehp_info.txt`: linha 1 = tag; linhas seguintes = nomes dos arquivos, na ordem.

## 2. Demais arquivos do banco (nomes **[obs]**, layout **[?]**)

Botão "Load all .bin files" lê: `CARD_Prop.bin`, `CARD_Genre.bin`, `CARD_Name_R.bin`, `CARD_Indx_R.bin`, `CARD_IntID.bin`, `CARD_Desc_R.bin`, `DICT_R.bin`, `CARD_Huff_R.bin`, `CARD_Named.bin`, `CARD_Same.bin`, mais `Archetypes_Names.txt` (externo, gerado/lido pelo editor).

- Textos: nomes/descrições com dicionário + Huffman (`DICT_R`, `CARD_Huff_R`, índice em `CARD_Indx_R`). Precisa Ghidra.
- `CARD_Genre.bin`: flags de "Card Genre" (Recover LP, Reduce LP, Special Summon, Destroy Monster, Pierce, Toon, Tuner, Synchro, Pendulum, ...) — é o que a IA do jogo e a busca usam.
- `CARD_Named.bin`: arquétipos (lista de ~200 nomes embutida: Toon, Archfiend, Elemental HERO, ..., D/D/D).
- `CARD_Same.bin`: relações filho→mãe com tipo 2 bytes: `00 00` Same Name, `00 01` Treated As, `01..05 00` Alt Art #1..#5 (é o equivalente do `alias` do EDOPro).
- `CARD_IntID.bin`: mapeamento id interno ↔ id/passcode.

## 3. Artes — pacotes CIP (Art Injector + "Yu-Gi-Oh! Tag Force CIP Tool" embutida)

| Pacote | Conteúdo |
|---|---|
| `cardm_j.cip` | Field Mini 64×64, `.gim` |
| `cardh_j.cip` | Duel Art 128×64, `.gim` |
| `cardj256_j.cip` | Album Art 256×256, `.jpg` (precisa da tabela de cores/cabeçalho JPEG da Konami — "pre-formatted .JPG with the Konami Color Table") |

Detecta tipos CIP / CPM (middle) / CPJ / CPL pela magic **[obs]**; imprime "Header size, Min/Max Card Number, Offset Table Top, Bitshift size" → tabela de offsets indexada por id com deslocamento em bits **[inf]**. Nomes de saída `%d.gim` / `%d_%d.gim` (id_arte). Injeção só se o arquivo couber em "Max Capacity" do slot **[obs]**. GIM: magic `MIG.00.1PSP`.

## 4. DLC `.YGC` (DLC Card Tool, writer em `0x402100`)

Nome padrão `YGTF000.YGC`, colocar na pasta do save. **[obs]**

```
off 0   "YGTF"  'h' '$' 00 00            (u16 em off 4 = 0x2468, usado como semente)
off 8   u32 hdr = 0x2E + 12*L            (L = tamanho do nome da DLC) = início do payload
off 12  6× { u16 (L+1); L× (char, 00); 00 00 }   nome repetido 6 vezes (idiomas) [inf]
        10 bytes 00                       (o par final em hdr-2 recebe o checksum do cabeçalho [inf])
off hdr u16 card_id; 4 bytes 00           (só a 1ª carta do vetor é escrita) [obs]
```

Pós-processamento, em ordem **[obs/inf]**:
1. `u16` em `fim-4`: `s=0x5847; s += payload[i] >> (i&3)` sobre `payload[0 .. len-4)`.
2. Embaralhamento: `n = ((0x2468*0x41C64E6D+0x3039)>>16) & 0x1FF` = **407** passos. Gera estados com `s = s*0xC2A29A69 - 0x2C23E982`; percorre de trás pra frente, deriva `i = ((s*0x41C64E6D+0x3039)>>16 & 0x7FFF) % (len-2)` e o seguinte com a mesma LCG, e troca os bytes `hdr+i` ↔ `hdr+j`.
3. `u16` em `hdr-2`: `s=0x4654; s += b` sobre `[0 .. hdr-2)`.
4. `u16` em `fim-2`: `x = K(jogo); x = ~(x + b)` sobre `[0 .. fim-2)`.

`K(jogo)`: TF1 `0x0573`, TF2 `0x5730`, TF3 `0x3750`, TF4 `0x7305`, TF5 `0x0375`, TF6 `0x5073`, TFS `0x5037`.

## 5. EHP (EHPTool)

Magic `EHP\x03` **[obs]**; extrai entradas para pasta + `ehp_info.txt` (lista usada no repack); repack gera `<nome>_modded.ehp`. Layout da tabela **[?]** (binário tem símbolos, fácil de fechar no Ghidra).

## Ponte com o EDOPro (`~/Downloads/ProjectIgnis`, v41.0.2)

`expansions/cards.cdb` (SQLite, 13.728 cartas): `datas(id, ot, alias, setcode, type, atk, def, level, race, attribute, category)` + `texts(id, name, desc, str1..16)`. Mapeamentos diretos: atk/def (÷10), level (em EDOPro `level` também codifica escalas pendulum nos bytes altos), attribute/race (bitmask no EDOPro → índice no TF), `alias` ↔ `CARD_Same`, `setcode` ↔ `CARD_Named`, `pics/` → CIP (64×64, 128×64, 256×256).

## Pendências

- Ghidra 12.1.4 instalado em `~/tools/ghidra_12.1.4_PUBLIC` (REA configurado com `GHIDRA_INSTALL_DIR`); pseudocódigo completo das 3 ferramentas regerável com `analyzeHeadless` + script `DumpAll.java`.
- Fechar: semântica dos bits de `CARD_Genre`, tabela do `CARD_Named`, formato do `DICT_R`, unswizzle dos `.gim` (`cardh`), cabeçalho JPEG Konami do `cardj256`.
- Tabela índice→valor de cada combo (Card Type, raça, atributo).
- Arquivos reais do jogo (ISO do TFS / `.bin` extraídos) para validar; `~/Downloads/NPJH00142` é só pack de texturas PNG do PPSSPP.
- Sem Wine na máquina: não dá para gerar `.YGC`/`.cip` de referência com os exe originais.

## Imagens das cartas — formato validado no jogo (2026-10-19)

- `cardh_j.cip` (carta grande): slot de 2 setores (4.096 bytes; o GIM de 0x1070 é truncado). **O cabeçalho vai até `0x80`**: GIM padrão até `0x70`, mais um sub-cabeçalho constante `40 00 00 00` + 12 zeros em `0x70`–`0x80` (deslocamento dos pixels). **Pixels DXT1 (ordem PSP: índices, cor0, cor1) a partir de `0x80`**, 128×64. Esse sub-cabeçalho **não pode ser sobrescrito**; foi isso que embaralhou as primeiras tentativas.
- Layout do atlas, com a arte reduzida a 84×84: atlas (0–80, 0–56) = arte no mesmo lugar; atlas (80–128, 0–16) = arte (0–48, 63–79); atlas (80–112, 24–40) = arte (48–80, 68–84). O resto é a barra do nome em japonês e áreas sem uso. Moldura, estrelas, atributo e ATK/DEF são desenhados pelo jogo.
- `cardj256_j.cip` (álbum): o jogo sobrescreve os primeiros 0xA0 bytes com o cabeçalho JPEG do EBOOT (`DAT_00177828`, XOR 0x5C) e decifra o resto com `x=(x*0xC6A1+0xD0F)>>1`, chave `x>>2`, semente BE em 0x9E.
- `cardm_j.cip` (miniatura): DXT1 puro 64×64 (2.048 bytes), a carta inteira com moldura.
- Os slots novos podem ficar depois do fim original do `.cip`: o jogo lê arquivos por `sce_lbn` usando a tabela que monta lendo o diretório do disco na inicialização.
- Evidência: `docs/evidencias/shiranui-artes-no-jogo.png`.
