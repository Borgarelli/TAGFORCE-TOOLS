extern int tf_draw(int player, int count);
extern int tf_param(unsigned short *ctx);
int efeito_compre(unsigned short *ctx)
{
    int n = tf_param(ctx);
    if (n > 0)
        tf_draw(ctx[1] ^ ctx[5], n);
    return 0;
}
