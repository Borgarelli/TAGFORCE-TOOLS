//==== 0x13230c -> FUN_0013230c@0013230c

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined4 FUN_0013230c(int param_1)

{
  undefined4 uVar1;
  int iVar2;
  uint uVar3;
  
  if (DAT_00556f3c == 0x7e) {
    uVar1 = 0x7d;
    if (0 < (int)(DAT_00556f44 & 1 << (_DAT_00556f40 & 0x1f))) {
      FUN_001d9958(DAT_0055b0e0 ^ _DAT_00556f40,1,0,
                   (DAT_0055b0e0 ^ _DAT_00556f40) != (uint)*(ushort *)(param_1 + 2));
      return 0x7d;
    }
  }
  else if (DAT_00556f3c < 0x7f) {
    if (DAT_00556f3c == 0x7d) {
      _DAT_00556f40 = _DAT_00556f40 + 1;
      uVar1 = 0x7e;
      if (1 < (int)_DAT_00556f40) {
        FUN_0007b45c();
        uVar1 = 0;
      }
    }
    else {
      uVar1 = 0;
    }
  }
  else {
    if (DAT_00556f3c == 0x7f) {
      _DAT_00556f40 = 0;
      FUN_0007b4ec();
      return 0x7e;
    }
    if (DAT_00556f3c == 0x80) {
      DAT_00556f44 = FUN_0007c7a8(*(undefined2 *)(param_1 + 2),1);
      uVar3 = DAT_00556f44 >> 0x1f;
      iVar2 = FUN_0007c7a8(1 - (uint)*(ushort *)(param_1 + 2),1);
      if (iVar2 < 0) {
        uVar3 = 1;
      }
      DAT_00556f44 = DAT_00556f44 | iVar2 << 1;
      if (uVar3 == 0) {
        return 0x7f;
      }
    }
    uVar1 = 0;
  }
  return uVar1;
}


//==== 0xd7e60 -> FUN_000d7e60@000d7e60

undefined4 FUN_000d7e60(void)

{
  int iVar1;
  
  iVar1 = FUN_0004bd38(0,1);
  if ((iVar1 != 0) && (iVar1 = FUN_0004bd38(1,1), iVar1 != 0)) {
    return 1;
  }
  return 0;
}


