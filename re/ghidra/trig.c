//==== 0xa924c -> thunk_FUN_000a8fd4@000a924c

undefined4 thunk_FUN_000a8fd4(ushort *param_1)

{
  int iVar1;
  uint uVar2;
  undefined4 uVar3;
  ushort uVar4;
  
  if (DAT_00556f48 == 1) {
    if (DAT_0055b170 == 0) {
      DAT_00556f48 = 2;
      return 0;
    }
    FUN_00077180();
    if (*param_1 == 0x2b4f) {
      return 0xffffffff;
    }
    return 1;
  }
  if (DAT_00556f48 == 2) {
    return 0xffffffff;
  }
  if (DAT_00556f48 != 0) {
    return 1;
  }
  iVar1 = FUN_001a9e7c();
  if (iVar1 == 0) {
    return 0xffffffff;
  }
  iVar1 = FUN_000bde78(param_1);
  if (iVar1 != 0) {
    FUN_000be164(param_1);
    return 0xffffffff;
  }
  uVar3 = 0x149;
  if ((param_1[2] != 0x10) && (uVar3 = 0x148, param_1[2] != 0xd)) {
    uVar3 = 0xfa;
  }
  uVar4 = *param_1;
  if (uVar4 != 0x2318) {
    if (0x2318 < uVar4) {
      if (uVar4 == 0x2b30) {
LAB_000a91e4:
        FUN_001b5940(param_1,uVar3,param_1[0xb]);
        DAT_00556f48 = DAT_00556f48 + 1;
        return 0;
      }
      if (uVar4 < 0x2b31) {
        if (uVar4 == 0x2695) goto LAB_000a91e4;
        if (uVar4 == 0x2934) {
          FUN_001b4f24(0xd5);
          uVar2 = *(uint *)(param_1 + 0x18);
          goto LAB_000a9194;
        }
        uVar4 = param_1[0xb];
      }
      else {
        if (uVar4 == 0x2b4f) {
          FUN_001b4f24(0x173);
          uVar2 = (uint)*param_1;
          goto LAB_000a9194;
        }
        if (uVar4 == 0x2c1c) goto LAB_000a91e4;
        uVar4 = param_1[0xb];
      }
LAB_000a90f4:
      FUN_001b5938(param_1,uVar3,uVar4);
LAB_000a9100:
      DAT_00556f48 = DAT_00556f48 + 1;
      return 0;
    }
    if (uVar4 != 0x1a58) {
      if (uVar4 < 0x1a59) {
        if ((uVar4 != 0x169f) && (uVar4 != 0x1971)) {
          uVar4 = param_1[0xb];
          goto LAB_000a90f4;
        }
      }
      else if ((uVar4 != 0x1f77) && (uVar4 != 0x21f8)) {
        FUN_001b5938(param_1,uVar3,param_1[0xb]);
        goto LAB_000a9100;
      }
    }
  }
  FUN_001b4f24(0xe5);
  uVar2 = (&DAT_005596d4)[(*(uint *)(param_1 + 0x18) & 0x1ff) * 2] & 0x3fff;
LAB_000a9194:
  FUN_001b4ffc(uVar2);
  FUN_001b5938(param_1,1,param_1[0xb]);
  DAT_00556f48 = DAT_00556f48 + 1;
  return 0;
}


//==== 0x99a4c -> FUN_00099a4c@00099a4c

void FUN_00099a4c(void)

{
  FUN_00086940();
  return;
}


//==== 0xa933c -> FUN_000a933c@000a933c

int FUN_000a933c(ushort *param_1,undefined4 param_2)

{
  int iVar1;
  int iVar2;
  ushort uVar3;
  ushort uVar4;
  
  iVar1 = FUN_004dabb0(*param_1,&DAT_00478554,0x124,0xc);
  if (DAT_00556f48 == 0) {
    if (iVar1 != 0) {
      if (*(code **)(iVar1 + 4) == FUN_00000000) {
        uVar3 = *param_1;
        goto LAB_000a93f8;
      }
      iVar2 = (**(code **)(iVar1 + 4))(param_1,param_2);
      if (iVar2 != 0) {
        uVar3 = *param_1;
        goto LAB_000a93f8;
      }
      goto LAB_000a93b0;
    }
    uVar3 = *param_1;
LAB_000a93f8:
    if (0x2800 < uVar3) {
      if (uVar3 == 0x2898) {
        uVar3 = param_1[1];
        goto LAB_000a950c;
      }
      if (uVar3 != 0x2a0f) goto LAB_000a9418;
LAB_000a947c:
      iVar2 = FUN_0019c568(param_1);
      if (iVar2 != 0) goto LAB_000a9418;
      if ((&DAT_00557ba0)[(param_1[1] & 1) * 0x362] == 0) {
        uVar3 = *param_1;
      }
      else {
        iVar1 = FUN_000bde78(param_1);
        if (iVar1 == 0) {
          FUN_001b5170(param_1[1],0x153);
          DAT_00556f48 = 2;
          return 0;
        }
        FUN_000be164(param_1);
        uVar3 = *param_1;
      }
      goto LAB_000a93b4;
    }
    if (uVar3 < 0x27ff) {
      if (((uVar3 == 0x220a) || (uVar3 == 0x2521)) || (uVar3 == 0x2163)) goto LAB_000a947c;
      goto LAB_000a9418;
    }
    uVar3 = param_1[1];
LAB_000a950c:
    iVar2 = FUN_0004af20(uVar3,1,0xd);
    if (iVar2 != 0) goto LAB_000a947c;
    uVar3 = *param_1;
    if (uVar3 == 0x2c68) {
      uVar4 = param_1[0xb];
      goto LAB_000a94dc;
    }
  }
  else {
LAB_000a9418:
    iVar2 = FUN_000a8fd4(param_1,param_2);
    if (iVar2 == 1) {
      if (DAT_00556f48 < 10) {
        DAT_00556f48 = 10;
        return 0;
      }
      if ((iVar1 == 0) || (*(code **)(iVar1 + 8) == FUN_00000000)) {
        iVar2 = 1;
      }
      else {
        DAT_00556f48 = DAT_00556f48 + -10;
        iVar2 = (**(code **)(iVar1 + 8))(param_1,param_2);
        DAT_00556f48 = DAT_00556f48 + 10;
      }
    }
    if (iVar2 != -1) {
      return iVar2;
    }
LAB_000a93b0:
    uVar3 = *param_1;
LAB_000a93b4:
    if (uVar3 == 0x2c68) {
      uVar4 = param_1[0xb];
      goto LAB_000a94dc;
    }
  }
  if ((uVar3 != 0x2cb3) && (uVar3 != 0x2b16)) {
    return -1;
  }
  uVar4 = param_1[0xb];
LAB_000a94dc:
  FUN_0005e114(uVar4,uVar3,1);
  return -1;
}


//==== 0xae44c -> FUN_000ae44c@000ae44c

undefined4 FUN_000ae44c(ushort *param_1,int param_2)

{
  ushort uVar1;
  bool bVar2;
  uint uVar3;
  code *pcVar4;
  int iVar5;
  uint uVar6;
  uint uVar7;
  undefined4 uVar8;
  
  uVar1 = *param_1;
  if (uVar1 == 0x2cb8) {
LAB_000ae550:
    bVar2 = true;
    iVar5 = DAT_00556f48;
    uVar3 = DAT_0055b170;
  }
  else {
    if (uVar1 == 0x2cec) {
      if ((param_2 != 0) || (iVar5 = FUN_000b9d9c(), iVar5 == 0)) goto LAB_000ae550;
    }
    else if (uVar1 == 0x2c29) goto LAB_000ae550;
    bVar2 = false;
    iVar5 = DAT_00556f48;
    uVar3 = DAT_0055b170;
  }
  DAT_0055b170 = uVar3;
  if (iVar5 == 0) {
    DAT_00556f48 = iVar5;
    uVar3 = FUN_000aa314(param_1,param_2);
    if (uVar3 == 0) {
      return 1;
    }
    uVar1 = *param_1;
    uVar8 = 0x102;
    if (uVar1 != 0x24e4) {
      if (uVar1 < 0x24e5) {
        uVar8 = 0x117;
        if ((uVar1 == 0x1599) || ((uVar1 != 0x1746 && (uVar8 = 0x103, uVar1 != 0x1522))))
        goto joined_r0x000ae4f4;
      }
      else if ((uVar1 != 0x2a79) && ((uVar1 != 0x2b65 && (uVar8 = 0x103, uVar1 != 0x2a0a))))
      goto joined_r0x000ae4f4;
      uVar8 = 0x104;
    }
joined_r0x000ae4f4:
    if ((bVar2) && (iVar5 = FUN_0001a14c(uVar3), iVar5 == 1)) {
      uVar7 = 0;
      uVar6 = 1;
      do {
        if (0 < (int)(uVar3 & uVar6)) {
          param_1[0x13] = (short)uVar7 + 1;
          DAT_00556f48 = 2;
          DAT_0055b170 = uVar7;
          return 0;
        }
        uVar7 = uVar7 + 1;
        uVar6 = 1 << (uVar7 & 0x1f);
      } while (uVar7 != 4);
      FUN_001b5c18(param_1,uVar8,uVar3);
    }
    else {
      FUN_001b5c18(param_1,uVar8,uVar3);
    }
    DAT_00556f48 = DAT_00556f48 + 1;
    return 0;
  }
  DAT_00556f48 = iVar5 + -2;
  if (iVar5 == 1) {
    uVar8 = 0x8008;
    if (param_1[1] == 0) {
      uVar8 = 8;
    }
    DAT_00556f48 = iVar5;
    param_1[0x13] = (short)uVar3 + 1;
    FUN_0005d3b8(uVar8,2,*param_1,uVar3 & 0xffff);
    DAT_00556f48 = DAT_00556f48 + 1;
    return 0;
  }
  iVar5 = FUN_004dabb0(*param_1,&DAT_00477ed4,0x68,0x10);
  if (iVar5 != 0) {
    uVar1 = param_1[0x13];
    if (uVar1 == 2) {
      if (*(code **)(iVar5 + 8) != FUN_00000000) {
        uVar8 = (**(code **)(iVar5 + 8))(param_1,param_2);
        goto LAB_000ae5dc;
      }
    }
    else {
      if (uVar1 == 3) {
        pcVar4 = *(code **)(iVar5 + 0xc);
      }
      else if (uVar1 == 1) {
        pcVar4 = *(code **)(iVar5 + 4);
      }
      else {
        pcVar4 = *(code **)(iVar5 + 0xc);
      }
      if (pcVar4 != FUN_00000000) {
        uVar8 = (*pcVar4)(param_1,param_2);
        goto LAB_000ae5dc;
      }
    }
  }
  uVar8 = 1;
LAB_000ae5dc:
  DAT_00556f48 = DAT_00556f48 + 2;
  return uVar8;
}


//==== 0xb1a20 -> FUN_000b1a20@000b1a20

undefined4 FUN_000b1a20(ushort *param_1,undefined4 param_2)

{
  ushort uVar1;
  bool bVar2;
  uint uVar3;
  int iVar4;
  uint uVar5;
  undefined4 uVar6;
  uint uVar7;
  undefined4 uVar8;
  uint uVar9;
  undefined4 uVar10;
  undefined4 uVar11;
  
  bVar2 = false;
  uVar3 = FUN_000aa1d4(*param_1);
  if (*param_1 - 0x2cd9 < 2) {
    iVar4 = FUN_0001a14c(*(undefined4 *)(param_1 + 0x18));
    bVar2 = iVar4 == 1;
  }
  if (DAT_00556f48 == 0) {
    iVar4 = FUN_000bde78(param_1);
    if (iVar4 != 0) {
      FUN_000be164(param_1);
      return 0xffffffff;
    }
    uVar7 = FUN_000aa314(param_1,param_2);
    if (uVar7 == 0) {
      return 0xffffffff;
    }
    uVar9 = 0;
    if (bVar2) {
      uVar5 = 1;
      do {
        if (0 < (int)(uVar7 & uVar5)) {
          uVar8 = 0x149;
          if ((param_1[2] != 0x10) && (uVar8 = 0x148, param_1[2] != 0xd)) {
            uVar8 = 0xfa;
          }
          param_1[0x13] = (short)uVar9 + 1;
          FUN_001b5938(param_1,uVar8,param_1[0xb]);
          DAT_00556f48 = DAT_00556f48 + 1;
          return 0;
        }
        uVar9 = uVar9 + 1;
        uVar5 = 1 << (uVar9 & 0x1f);
      } while (uVar9 != 3);
    }
    FUN_001b4f24(0xd1);
    FUN_001b4ffc(*param_1);
    uVar8 = FUN_000aa248(*param_1,0);
    uVar6 = FUN_000aa248(*param_1,1);
    uVar11 = 0;
    uVar10 = 0x1ac;
    if (uVar3 == 3) {
      uVar10 = FUN_000aa248(*param_1,2);
      uVar11 = 0x1ac;
    }
    FUN_001b5bd8(param_1,1,uVar8,uVar6,uVar10,uVar11,uVar7 | 1 << (uVar3 & 0x1f));
LAB_000b1c20:
    DAT_00556f48 = DAT_00556f48 + 1;
    return 0;
  }
  if (DAT_00556f48 == 1) {
    if (bVar2) {
      if (DAT_0055b170 == 0) {
        return 0xffffffff;
      }
    }
    else {
      uVar7 = DAT_0055b170 + 1;
      param_1[0x13] = (ushort)uVar7;
      if (*param_1 == 0x2d31) {
        FUN_000775a8(param_1[1],0x2d31,1,(uVar7 & 0xffff) * 0x2000 + (uint)param_1[0xb] & 0xffff);
        uVar1 = param_1[0x13];
      }
      else {
        uVar1 = param_1[0x13];
      }
      if ((uint)uVar1 == uVar3 + 1) {
        return 0xffffffff;
      }
    }
    FUN_00077180(param_1);
    if (!bVar2) {
      uVar8 = 0x8008;
      if (param_1[1] == 0) {
        uVar8 = 8;
      }
      FUN_0005d3b8(uVar8,2,*param_1,DAT_0055b170 & 0xffff);
    }
    goto LAB_000b1c20;
  }
  DAT_00556f48 = DAT_00556f48 + -2;
  iVar4 = FUN_004dabb0(*param_1,&DAT_00477ed4,0x68,0x10);
  if (iVar4 != 0) {
    uVar1 = param_1[0x13];
    if (uVar1 == 2) {
      if (*(code **)(iVar4 + 8) != FUN_00000000) {
        uVar8 = (**(code **)(iVar4 + 8))(param_1,param_2);
        goto LAB_000b1af8;
      }
    }
    else if (uVar1 == 3) {
      if (*(code **)(iVar4 + 0xc) != FUN_00000000) {
        uVar8 = (**(code **)(iVar4 + 0xc))(param_1,param_2);
        goto LAB_000b1af8;
      }
    }
    else if ((uVar1 == 1) && (*(code **)(iVar4 + 4) != FUN_00000000)) {
      uVar8 = (**(code **)(iVar4 + 4))(param_1,param_2);
      goto LAB_000b1af8;
    }
  }
  uVar8 = 1;
LAB_000b1af8:
  DAT_00556f48 = DAT_00556f48 + 2;
  return uVar8;
}


//==== 0xb04b8 -> FUN_000b04b8@000b04b8

int FUN_000b04b8(undefined2 *param_1,undefined4 param_2)

{
  int iVar1;
  int iVar2;
  
  iVar1 = FUN_004dabb0(*param_1,&DAT_00479564,0x140,0xc);
  iVar2 = 1;
  if (iVar1 != 0) {
    if (DAT_00556f4c == 0) {
      iVar2 = (**(code **)(iVar1 + 4))(param_1,param_2);
      if (iVar2 == 1) {
        DAT_00556f48 = 0;
        DAT_00556f4c = DAT_00556f4c + 1;
        return 0;
      }
    }
    else {
      if ((*(code **)(iVar1 + 8) != FUN_00000000) &&
         (iVar1 = (**(code **)(iVar1 + 8))(), iVar1 == 0)) {
        return 0;
      }
      iVar2 = 1;
      DAT_00556f4c = 0;
      DAT_00556f48 = 0;
    }
  }
  return iVar2;
}


