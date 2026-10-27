#include "tf.h"

static int is_banish_trigger(u32 card)
{
    switch (card) {
    TF_BANISH_CASES
        return 1;
    }
    return 0;
}

int tf_hook_banish(u32 player, u32 *desc, u32 flags, int param4)
{
    u32 d = *desc;
    u32 card = d & 0x3fff;
    u32 high = (d >> 14) & 1;
    u32 uid = ((d & 0x3fffffff) >> 22) * 2 + high;
    u32 extra = (uid & 0x1ff) | (player & 1) << 9 | 0x4000 | ((flags & 1) ^ player & 1) << 20 | 0x2200000;
    int moved;

    if (param4)
        extra |= 0x10000000;
    moved = tf_banish(player, desc, flags, param4);
    if (moved && !(flags & 0x80) && is_banish_trigger(card))
        tf_enqueue_trigger(high << 31 | card | TF_EVENT_BANISHED, uid, extra);
    return moved;
}

/* Chamado pelo motor com 5 args ($t0 = p5): a entrada em asm repassa a p5 pela pilha (O32). */
TF_ENTRY6(tf_check_battle_destroy, tf_check_battle_destroy_c);

int tf_check_battle_destroy_c(int p1, int p2, int p3, u8 *p4, u8 *p5)
{
    if (tf_has_lingering(p4[0], 0xd, TF_SMITH_ID) && tf_check_race(p4[0], p4[1], 2))
        return 0;
    return tf_ecall6(p1, p2, p3, (u32)p4, (u32)p5, 0, (u32)&tf_battle_destroy_check);
}

int tf_is_synchro_mat_trigger(u32 card)
{
    return (card - 0xe15u < 2u) || card == TF_SMITH_ID;
}

int shiranui_solitaire_cost(u16 *ctx, u32 player, u32 zone, u32 flags)
{
    return tf_tribute_cost_filter(ctx, player, zone, flags) && tf_check_race(player, zone, 2);
}
