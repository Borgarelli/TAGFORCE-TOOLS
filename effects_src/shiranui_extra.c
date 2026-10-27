#include "tf.h"

/* Filtro de critério (FUN_00170050). Para cartas com 2 critérios em 0x485AE0 e listadas em
 * 0x48DB50, o motor usa o critério 1 quando este valor != 0. As cartas novas usam o critério 1
 * para o efeito do DISPATCH tipo 2 (gatilhos como "banida"/"destruída") e o 0 para os demais. */
int tf_hook_effect_filter(u16 *ctx)
{
    switch (ctx[0]) {
    TF_FILTER_KIND2_CASES
        return ctx[3] != 0x26 && ctx[4] == 2;
    }
    return tf_effect_filter(ctx);
}

/* Shiranui Shogunsaga — custo: bane 1 Zumbi do GY (FUN_000a9a04, que já pergunta "usar?").
 * Antes do motor banir a carta escolhida, guarda o ATK original dela em ctx[0x13]. */
int shiranui_shogunsaga_cost(u16 *ctx, u32 p2)
{
    if (tf_sub_state == 2)
        ctx[0x13] = tf_card_orig_atk(*tf_selected(1) & 0x3fff);
    return tf_cost_banish_gy(ctx, p2);
}

/* Shiranui Shogunsaga — resolução: ganha ATK = ATK original do banido até o fim do turno.
 * Usa a entrada (id, 1, 0) na tabela de ATK 0x473AC4 (modo 2 = +valor até o fim do turno). */
int shiranui_shogunsaga_resolve(u16 *ctx)
{
    u32 pos = tf_uid_pos(ctx[0xb]);
    if (pos != 0xffffffffu && ctx[0x13])
        tf_mod(pos & 0xff, (pos >> 8) & 0xff, ctx[0], 2, ctx[0x13]);
    return TF_DONE;
}

/* Critério: monstro banido com DEF 0 (FUN_00182b68 + FUN_00183034, flags 0x14 = alvo). */
int shiranui_crit_banished_def0(u16 *rec, u32 player)
{
    int def = 0;
    return tf_ecall6(player, rec[0], (u32)&tf_cb_def_eq, (u32)&def, *(u32 *)(rec + 4), 0x14,
                     (u32)&tf_crit_banished);
}

