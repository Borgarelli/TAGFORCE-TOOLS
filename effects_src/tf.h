typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;

#define TF_START 0x80
#define TF_DONE 0

extern int tf_state;
extern int tf_scratch;
extern int tf_scratch2;

extern int tf_draw(int player, int count);
extern void tf_batch_begin(void);
extern void tf_batch_end(void);
extern void tf_discard_choose(int player, int count, int flags, int by_opponent);

static inline int tf_owner(u16 *ctx) { return ctx[1]; }

#define TF_EVENT_BANISHED 0x40510000

extern u32 tf_inst[];
extern int tf_banish(u32 player, u32 *desc, u32 flags, int param4);
extern void tf_enqueue_trigger(u32 desc, u32 uid, u32 extra);
extern int tf_has_lingering(u32 player, u32 kind, u32 card);
extern int tf_check_race(u32 player, u32 zone, u32 race);
extern int tf_battle_destroy_check(int p1, int p2, int p3, u8 *p4, u8 *p5);
extern int tf_tribute_cost_filter(u16 *ctx, u32 player, u32 zone, u32 flags);

static inline u32 tf_inst_card(u32 uid) { return tf_inst[uid * 2] & 0x3fff; }

/* O motor (ABI do PSP) passa o 5º/6º argumento em $t0/$t1; o zig/clang (O32) usa a pilha.
 * tf_ecall6 chama uma função do motor com 6 argumentos: o 7º é o endereço da função. */
extern int tf_ecall6(u32 a0, u32 a1, u32 a2, u32 a3, u32 t0, u32 t1, u32 fn);
__asm__(".text\n.globl tf_ecall6\n.type tf_ecall6,@function\n.set push\n.set noreorder\n"
        "tf_ecall6:\n lw $t0,16($sp)\n lw $t1,20($sp)\n lw $t9,24($sp)\n jr $t9\n nop\n.set pop\n");

/* Gera uma entrada chamável pelo motor (5º arg em $t0, 6º em $t1) que repassa a uma função C O32. */
#define TF_ENTRY6(name, impl) \
    __asm__(".text\n.globl " #name "\n.type " #name ",@function\n.set push\n.set noreorder\n" \
            #name ":\n addiu $sp,$sp,-32\n sw $ra,28($sp)\n sw $t0,16($sp)\n sw $t1,20($sp)\n" \
            " jal " #impl "\n nop\n lw $ra,28($sp)\n jr $ra\n addiu $sp,$sp,32\n.set pop\n")

extern int tf_sub_state;                      /* DAT_00556f48: sub-estado dos custos/seleções */
extern u32 *tf_selected(int n);               /* FUN_001b8cdc: carta escolhida na seleção */
extern int tf_card_orig_atk(u32 card);        /* FUN_004dab20 */
extern u32 tf_uid_pos(u32 uid);               /* FUN_0001b060: uid -> player | zone<<8, ou -1 */
extern void tf_apply_mod(void);               /* FUN_0005dc7c(player, zone, card, mode, amount) */
extern int tf_cost_banish_gy(u16 *ctx, u32 p2);   /* FUN_000a9a04 */
extern int tf_effect_filter(u16 *ctx);        /* FUN_00170050 */
extern void tf_crit_banished(void);           /* FUN_00182b68 (6 args) */
extern void tf_cb_def_eq(void);               /* FUN_00183034: DEF == *param */

static inline void tf_mod(u32 player, u32 zone, u32 card, u32 mode, u32 amount)
{
    tf_ecall6(player, zone, card, mode, amount, 0, (u32)&tf_apply_mod);
}
