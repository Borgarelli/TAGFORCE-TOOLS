#include "tf.h"

int shiranui_squire_banished(u16 *ctx)
{
    int player = tf_owner(ctx);
    switch (tf_state) {
    case TF_START:
        if (tf_draw(player, 1) < 0)
            return TF_DONE;
        return 0x7f;
    case 0x7f:
        tf_batch_begin();
        return 0x7e;
    case 0x7e:
        tf_discard_choose(player, 1, 0, 0);
        return 0x7d;
    case 0x7d:
        tf_batch_end();
        return TF_DONE;
    }
    return TF_DONE;
}
