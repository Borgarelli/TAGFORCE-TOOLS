//==== 0x1a90c4 -> FUN_001a90c4@001a90c4

uint * FUN_001a90c4(ushort *param_1)

{
  ushort uVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  uint uVar5;
  uint *puVar6;
  int iVar7;
  uint *puVar8;
  uint uVar9;
  int iVar10;
  uint *puVar11;
  
  uVar1 = param_1[4];
  uVar5 = (uint)*param_1;
  if (uVar1 == 1) {
    puVar11 = (uint *)&UNK_004998dc;
    iVar10 = DAT_004998d8 + -1;
    iVar7 = 0;
    goto LAB_001a9114;
  }
  if (uVar1 != 0) {
    if (uVar1 != 2) {
      if (uVar1 != 3) {
        return (uint *)0x0;
      }
      if ((ushort)(param_1[2] - 10) < 2) {
        puVar11 = (uint *)&UNK_004adc24;
        iVar10 = DAT_004adc20 + -1;
        iVar7 = 0;
      }
      else {
        puVar11 = (uint *)&UNK_004add60;
        iVar10 = DAT_004add5c + -1;
        iVar7 = 0;
      }
      goto LAB_001a9114;
    }
    if (param_1[3] != 0x26) {
      puVar11 = (uint *)&UNK_004a5d30;
      iVar10 = DAT_004a5d2c + -1;
      iVar7 = 0;
      goto LAB_001a9114;
    }
  }
  puVar11 = (uint *)&DAT_0048ebb0;
  iVar10 = DAT_0048ebac + -1;
  iVar7 = 3;
LAB_001a9114:
  iVar3 = iVar7 << 3;
  iVar2 = iVar10;
  if (iVar7 < iVar10) {
    do {
      while (iVar4 = (iVar2 + iVar7) / 2, uVar5 <= puVar11[iVar4 * 6]) {
        iVar3 = iVar7 << 3;
        iVar2 = iVar4;
        if (iVar4 <= iVar7) goto LAB_001a9178;
      }
      iVar7 = iVar4 + 1;
    } while (iVar7 < iVar2);
    iVar3 = iVar7 * 8;
  }
LAB_001a9178:
  puVar8 = (uint *)((int)puVar11 + (iVar7 * 0x20 - iVar3));
  uVar9 = *puVar8;
  if (uVar9 != uVar5) {
    if (uVar1 != 0) {
      return (uint *)0x0;
    }
    iVar7 = FUN_004dab10(uVar5);
    if (iVar7 == 3) {
      return puVar11 + 6;
    }
    if (iVar7 == 6) {
      return puVar11 + 0xc;
    }
    if (iVar7 != 2) {
      return (uint *)0x0;
    }
    return puVar11;
  }
  iVar2 = FUN_001a85ec(param_1);
  if ((0 < iVar7) && (puVar8[-6] == uVar9)) {
    puVar6 = puVar8 + -0xc;
    iVar3 = 0;
    iVar4 = iVar7 + -1;
    do {
      iVar7 = iVar7 + -1;
      if (iVar3 == iVar4) break;
      uVar5 = *puVar6;
      iVar3 = iVar3 + 1;
      puVar6 = puVar6 + -6;
    } while (puVar8[-6] == uVar5);
  }
  if ((iVar2 + iVar7 <= iVar10) && (uVar9 == puVar11[(iVar2 + iVar7) * 6])) {
    return puVar11 + (iVar2 + iVar7) * 6;
  }
  return puVar11 + iVar7 * 6;
}


//==== 0xf1198 -> FUN_000f1198@000f1198

undefined4 FUN_000f1198(undefined4 param_1)

{
  undefined4 uVar1;
  
  uVar1 = FUN_001a987c();
  FUN_0006ee4c(param_1,uVar1);
  return 0;
}


//==== 0x98ebc -> FUN_00098ebc@00098ebc

uint FUN_00098ebc(ushort *param_1,uint param_2,uint param_3)

{
  ushort uVar1;
  int iVar2;
  uint uVar3;
  
  iVar2 = FUN_00086940();
  if (iVar2 == 0) {
    return 0;
  }
  uVar1 = *param_1;
  if (uVar1 == 0x1bfc) {
    iVar2 = FUN_0000d238(param_2,param_3,param_1[1],param_1[2]);
    if (iVar2 == 8) {
      return 1;
    }
    iVar2 = FUN_0016f934(param_1,param_2,param_3);
    if (iVar2 != 0) {
      return 1;
    }
    return 0;
  }
  if (uVar1 < 0x1bfd) {
    if (uVar1 == 0x1abc) {
LAB_000991e8:
      iVar2 = FUN_00011acc(param_2,param_3);
      if (iVar2 == 0) {
        return 0;
      }
      uVar3 = FUN_0000db10(param_1[1],param_1[2]);
      if (uVar3 == (param_2 & 0xff | (param_3 & 0xff) << 8)) {
        return 0;
      }
      return 1;
    }
    if (uVar1 < 0x1abd) {
      if (uVar1 != 0xebf) {
        if (uVar1 < 0xec0) {
          if (uVar1 != 0xeaa) {
            return 0;
          }
          if ((&DAT_00557bdb)[param_3 * 0x18 + (param_2 & 1) * 0xd88] != '\0') {
            iVar2 = FUN_0001be14(param_2,param_3);
            if (iVar2 == 0x18a7) {
              return 0;
            }
            return 1;
          }
          return 1;
        }
        if (uVar1 == 0x10f6) {
          iVar2 = FUN_0000e4ec(param_2,param_3,0x12f5);
          return (uint)(iVar2 == 0);
        }
        if (uVar1 != 0x1591) {
          return 0;
        }
      }
    }
    else {
      if (uVar1 < 0x1b4b) {
        if (0x1b44 < uVar1) {
          if ((&DAT_00557bdb)[param_3 * 0x18 + (param_2 & 1) * 0xd88] == '\0') {
            return 1;
          }
          iVar2 = FUN_0003a220(param_2,param_3);
          uVar3 = FUN_004daae0(*param_1);
          return (uint)(iVar2 != 1 << (uVar3 & 0x1f));
        }
        if (uVar1 != 0x1b00) {
          return 0;
        }
        iVar2 = param_3 * 0x18 + (param_2 & 1) * 0xd88;
        if (*(char *)((int)&DAT_00557bd4 + iVar2 + 7) == '\0') {
          return 1;
        }
        if (*(char *)((int)&DAT_00557bd4 + iVar2 + 6) == '\0') {
          iVar2 = FUN_0001d7a4(param_2,param_3);
          if (iVar2 != 0) {
            return 0;
          }
          return 1;
        }
        return 1;
      }
      if (uVar1 != 0x1bb6) {
        return 0;
      }
    }
  }
  else if (uVar1 != 0x21cd) {
    if (uVar1 < 0x21ce) {
      if (uVar1 == 0x1d16) {
        uVar3 = (uint)param_1[1];
        if ((int)DAT_005572c0 == 1 - uVar3) {
          iVar2 = FUN_001ad2a4(param_2,param_3);
          if (iVar2 != 0) {
            return 0;
          }
          uVar3 = (uint)param_1[1];
        }
        if ((int)DAT_005572c1 != 1 - uVar3) {
          return 1;
        }
        iVar2 = FUN_001ad344(param_2,param_3);
        if (iVar2 == 0) {
          return 1;
        }
        return 0;
      }
      if (uVar1 < 0x1d17) {
        if (uVar1 != 0x1c64) {
          return 0;
        }
      }
      else if (uVar1 != 0x2174) {
        if (uVar1 != 0x21cb) {
          return 0;
        }
        if ((&DAT_00557bda)[param_3 * 0x18 + (param_2 & 1) * 0xd88] != '\0') {
          return 1;
        }
        return 0;
      }
    }
    else {
      if (uVar1 == 0x2641) {
        return ((&DAT_00557be8)[(param_2 & 1) * 0x362 + param_3 * 6] & 7) >> 2;
      }
      if (uVar1 < 0x2642) {
        if (uVar1 != 0x2211) {
          if (uVar1 == 0x23f9) {
            uVar3 = FUN_001ad344(param_2,param_3);
            return uVar3;
          }
          return 0;
        }
        if (param_1[3] != 7) {
          return 0;
        }
        uVar3 = *(uint *)(param_1 + 0x18);
        if ((uVar3 & 0x1ff) !=
            (((&DAT_00557bd4)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x3fffffff) >> 0x16) * 2 -
            ((int)((&DAT_00557bd4)[(param_2 & 1) * 0x362 + param_3 * 6] << 0x11) >> 0x1f)) {
          return 0;
        }
        if ((uVar3 << 0x16 ^ uVar3 << 0xe) >> 0x1f != 1 - param_1[1]) {
          return 0;
        }
        return 1;
      }
      if (uVar1 != 0x2979) {
        if (uVar1 != 0x2aee) {
          return 0;
        }
        if ((param_1[7] == 0) && (param_2 != 1 - param_1[1])) {
          return 0;
        }
        goto LAB_000991e8;
      }
    }
  }
  if (((((&DAT_00557bd4)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x3fffffff) >> 0x16) * 2 -
       ((int)((&DAT_00557bd4)[(param_2 & 1) * 0x362 + param_3 * 6] << 0x11) >> 0x1f) !=
       (uint)param_1[0xb]) &&
     ((iVar2 = FUN_001ad2a4(param_2,param_3), iVar2 != 0 ||
      (iVar2 = FUN_001ad344(param_2,param_3), iVar2 != 0)))) {
    return 1;
  }
  return 0;
}


//==== 0x88ef4 -> FUN_00088ef4@00088ef4

void FUN_00088ef4(void)

{
  FUN_00086940();
  return;
}


//==== 0xf4e50 -> FUN_000f4e50@000f4e50

undefined4 FUN_000f4e50(int param_1)

{
  uint uVar1;
  int iVar2;
  int iVar3;
  
  uVar1 = (uint)(*(ushort *)(param_1 + 2) ^ *(ushort *)(param_1 + 10));
  iVar2 = FUN_000f48c4();
  iVar3 = FUN_0007e220(param_1);
  if (iVar3 == 0x12da) {
    uVar1 = 1 - uVar1;
  }
  if (iVar2 < 0) {
    uVar1 = 1 - uVar1;
    iVar2 = -iVar2;
  }
  if (0 < iVar2) {
    FUN_0007c7a8(uVar1,iVar2);
  }
  return 0;
}


//==== 0xc3190 -> FUN_000c3190@000c3190

void FUN_000c3190(int param_1)

{
  int iVar1;
  
  iVar1 = FUN_000f48c4();
  if (iVar1 == 0) {
    return;
  }
  FUN_0004bd38(*(ushort *)(param_1 + 2) ^ *(ushort *)(param_1 + 10),iVar1);
  return;
}


//==== 0x1069fc -> FUN_001069fc@001069fc

undefined4 FUN_001069fc(short *param_1)

{
  int iVar1;
  
  if ((*param_1 == 0x12ea) && (iVar1 = FUN_00028310(0x12fb), 0 < iVar1)) {
    return 0;
  }
  FUN_000f10bc(param_1);
  return 0;
}


//==== 0xc7d40 -> FUN_000c7d40@000c7d40

undefined4 FUN_000c7d40(short *param_1,undefined4 param_2)

{
  undefined4 uVar1;
  int iVar2;
  
  if ((*param_1 == 0x12ea) && (iVar2 = FUN_00028310(0x12fb), 0 < iVar2)) {
    return 0;
  }
  uVar1 = FUN_000c2ff8(param_1,param_2);
  return uVar1;
}


//==== 0x1719b8 -> FUN_001719b8@001719b8

undefined4 FUN_001719b8(ushort *param_1)

{
  ushort uVar1;
  ushort uVar2;
  undefined4 uVar3;
  int iVar4;
  uint *puVar5;
  int *piVar6;
  uint uVar7;
  uint uVar8;
  
  uVar2 = param_1[1] ^ param_1[5];
  uVar3 = FUN_00170050();
  if (DAT_00556f4c == 1) {
    FUN_001b8354(uVar2,6,*param_1);
    DAT_00556f4c = DAT_00556f4c + 1;
    return 0;
  }
  if (DAT_00556f4c == 2) {
    iVar4 = FUN_001b8558();
    if (0xc < iVar4) {
      puVar5 = (uint *)FUN_001b850c();
      uVar8 = *puVar5;
      uVar3 = FUN_001b8558();
      puVar5 = (uint *)FUN_001b850c();
      uVar7 = *puVar5;
      piVar6 = (int *)FUN_001b850c();
      FUN_0016f438(param_1,(uVar8 & 0x7fff) >> 0xe,uVar3,
                   ((uVar7 & 0x3fffffff) >> 0x16) * 2 - ((*piVar6 << 0x11) >> 0x1f));
      return 1;
    }
    uVar3 = FUN_001b8558();
    FUN_0016f2c4(param_1,uVar2,uVar3);
    return 1;
  }
  if (DAT_00556f4c == 0) {
    iVar4 = FUN_0019c380(uVar2,*param_1,uVar3);
    if (iVar4 == 0) {
      uVar3 = 1;
    }
    else {
      if (iVar4 != 1) goto LAB_00171a8c;
      uVar1 = *param_1;
      if (uVar1 != 0x2019) {
        if (uVar1 < 0x201a) {
          if ((uVar1 != 0xda5) && (uVar1 != 0x168f)) goto LAB_00171a8c;
        }
        else if ((uVar1 != 0x21fe) && ((uVar1 != 0x228b && (uVar1 != 0x2147)))) {
LAB_00171a8c:
          iVar4 = FUN_0007d380(param_1);
          if (iVar4 == 0) {
            FUN_001b50f0(uVar2,0x5e);
          }
          else {
            FUN_001b50f0(uVar2,0xf6);
          }
          DAT_00556f4c = DAT_00556f4c + 1;
          return 0;
        }
      }
      FUN_001b8500(0);
      uVar3 = 0;
      DAT_00556f4c = 2;
    }
  }
  else {
    uVar3 = 1;
  }
  return uVar3;
}


