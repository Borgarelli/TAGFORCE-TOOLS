//==== 0xf48c4 -> FUN_000f48c4@000f48c4

uint FUN_000f48c4(ushort *param_1)

{
  ushort uVar1;
  uint uVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  
  uVar2 = (uint)(param_1[1] ^ param_1[5]);
  iVar3 = FUN_0007e220();
  if (iVar3 == 0x12da) {
    uVar2 = 1 - uVar2;
    iVar3 = FUN_004dabb0(*param_1,&DAT_0047ff0c,0x10d,4);
  }
  else {
    iVar3 = FUN_004dabb0(*param_1,&DAT_0047ff0c,0x10d,4);
  }
  if (iVar3 != 0) {
    return (int)*(short *)(iVar3 + 2);
  }
  uVar1 = *param_1;
  if (uVar1 != 0x1d22) {
    if (uVar1 < 0x1d23) {
      if (uVar1 == 0x17d6) {
        iVar3 = FUN_0000e4ec(param_1[1],0xd,0x17d6);
        return iVar3 + 1;
      }
      if (0x17d6 < uVar1) {
        if (uVar1 == 0x1966) {
          if (((uint)param_1[1] != (*(uint *)(param_1 + 0x18) & 0x1fffff) >> 0x14) &&
             ((uint)param_1[1] == (*(uint *)(param_1 + 0x18) & 0x3ff) >> 9)) {
            return 2;
          }
          return 1;
        }
        if (0x1966 < uVar1) {
          if (uVar1 == 0x1ce9) {
            if (param_1[3] != 7) {
              return 1;
            }
            return 2;
          }
          if (uVar1 == 0x1cf5) {
            if (param_1[4] != 3) {
              return 1;
            }
            return 2;
          }
          if (uVar1 != 0x1bf9) {
            return 0;
          }
          if (param_1[0x16] != 0) {
            return 3;
          }
          return 2;
        }
        if (uVar1 == 0x1888) {
          iVar3 = FUN_00035144(uVar2,0x1888);
          return iVar3 + 1;
        }
        if (uVar1 != 0x18f9) {
          return 0;
        }
        if ((&DAT_00557ba0)[(uVar2 & 1) * 0x362] != 0) {
          return 0;
        }
        iVar3 = FUN_0002aaa8(uVar2);
        uVar2 = (uint)param_1[2];
        iVar5 = 0;
        if (uVar2 < 0xd) {
          if ((((&DAT_00557bd4)[(param_1[1] & 1) * 0x362 + uVar2 * 6] & 0x3fffffff) >> 0x16) * 2 -
              ((int)((&DAT_00557bd4)[(param_1[1] & 1) * 0x362 + uVar2 * 6] << 0x11) >> 0x1f) ==
              (uint)param_1[0xb]) {
            iVar5 = 1;
            if (((&DAT_00557be8)[(param_1[1] & 1) * 0x362 + uVar2 * 6] & 0x400) != 0) {
              iVar5 = 0;
            }
          }
          else {
            iVar5 = 0;
          }
        }
        if (iVar5 != iVar3) {
          return 0;
        }
        return 2;
      }
      if (uVar1 == 0x1501) {
        if (-1 < (int)(5 - (&DAT_00557ba0)[(uVar2 & 1) * 0x362])) {
          return 5 - (&DAT_00557ba0)[(uVar2 & 1) * 0x362];
        }
        return 0;
      }
      if (uVar1 < 0x1502) {
        if (uVar1 == 0xd92) {
          iVar3 = FUN_00029c90(1 - uVar2,FUN_004dabf8);
          return iVar3 << 1;
        }
        if (uVar1 == 0x14e2) {
          return *(uint *)(param_1 + 0x18);
        }
        return 0;
      }
      if (uVar1 == 0x16bd) {
        iVar3 = 7 - (&DAT_00557ba0)[(~uVar2 & 1) * 0x362];
        if (iVar3 < 0) {
          iVar3 = 0;
        }
        return -iVar3;
      }
      if (uVar1 == 0x1776) {
        if (param_1[0x13] != 2) {
          return 1;
        }
        return 2;
      }
      if (uVar1 != 0x1567) {
        return 0;
      }
LAB_000f4bf4:
      if (-1 < (int)(2 - (&DAT_00557ba0)[(uVar2 & 1) * 0x362])) {
        return 2 - (&DAT_00557ba0)[(uVar2 & 1) * 0x362];
      }
      return 0;
    }
    if (uVar1 == 0x248a) {
      iVar3 = DAT_00557b94 - DAT_0055891c;
      if (iVar3 < -iVar3) {
        iVar3 = -iVar3;
      }
      return iVar3 / 2000;
    }
    if (0x248a < uVar1) {
      if (uVar1 == 0x2be4) {
        if (param_1[4] != 1) {
          return 1;
        }
        return 2;
      }
      if (0x2be4 < uVar1) {
        if (uVar1 == 0x2cb9) {
          uVar2 = FUN_001a9c54(param_1);
          return uVar2;
        }
        if (uVar1 != 0x2d14) {
          if (uVar1 != 0x2c0a) {
            return 0;
          }
          uVar2 = FUN_0002c4f8(1 - (uint)param_1[1],1);
          return uVar2;
        }
        uVar2 = FUN_00011240(uVar2,0xd,0x2d14);
        return uVar2;
      }
      if (uVar1 == 0x251e) {
        uVar2 = FUN_0002b538(uVar2,1,1,FUN_004db0b8);
        return uVar2;
      }
      if (uVar1 != 0x28b6) {
        return 0;
      }
      iVar3 = FUN_0002a36c(uVar2,0xb);
      iVar5 = FUN_0002a36c(uVar2,0xc);
      iVar4 = FUN_0002a36c(uVar2,0x10);
      return (uint)(0 < iVar3) + (uint)(0 < iVar5) + (uint)(0 < iVar4);
    }
    if (uVar1 != 0x1f78) {
      if (uVar1 < 0x1f79) {
        if (uVar1 == 0x1dc3) {
          uVar2 = FUN_0002ae10(uVar2,FUN_004dae98);
          return uVar2;
        }
        if (uVar1 != 0x1e96) {
          return 0;
        }
        return (uint)(param_1[3] == 0x15);
      }
      if (uVar1 == 0x22cc) {
        return *(uint *)(param_1 + 0x18) >> 0x1b;
      }
      if (uVar1 != 0x23a5) {
        if (uVar1 != 0x20df) {
          return 0;
        }
        goto LAB_000f4bf4;
      }
    }
  }
  return (uint)param_1[0x16];
}


//==== 0x7c7a8 -> FUN_0007c7a8@0007c7a8

void FUN_0007c7a8(undefined4 param_1,undefined4 param_2)

{
  FUN_0007bb14(param_1,param_2,1,0);
  return;
}


//==== 0x6ee4c -> FUN_0006ee4c@0006ee4c

void FUN_0006ee4c(undefined4 param_1,undefined4 param_2)

{
  FUN_0006eba0(param_1,param_2,0x10,2);
  return;
}


//==== 0x1a987c -> FUN_001a987c@001a987c

undefined4 FUN_001a987c(undefined4 param_1)

{
  int iVar1;
  undefined4 uVar2;
  
  iVar1 = FUN_001a90c4();
  if ((iVar1 != 0) && (*(int *)(iVar1 + 8) != 0)) {
    DAT_00556f5c = DAT_00556f5c + 1;
    uVar2 = FUN_001a963c(param_1,*(int *)(iVar1 + 8));
    DAT_00556f5c = DAT_00556f5c + -1;
    return uVar2;
  }
  return 0xffffffff;
}


//==== 0x86940 -> FUN_00086940@00086940

/* WARNING: Removing unreachable block (ram,0x000868f8) */
/* WARNING: Removing unreachable block (ram,0x0008690c) */
/* WARNING: Removing unreachable block (ram,0x00086914) */

undefined4 FUN_00086940(short *param_1,uint param_2,uint param_3,uint param_4)

{
  short sVar1;
  int iVar2;
  int iVar3;
  uint uVar4;
  int iVar5;
  undefined4 uVar6;
  uint uVar7;
  int iVar8;
  uint *puVar9;
  uint uStack_40;
  
  if (DAT_00556f70 != (uint *)0x0) {
    *DAT_00556f70 = param_4 | *DAT_00556f70;
    return 1;
  }
  uVar7 = param_4 & 3;
  if ((((uVar7 == 3) || ((param_4 & 0x4000) != 0)) || ((param_4 & 0x8000) != 0)) &&
     (iVar2 = FUN_0007de9c(param_1), iVar2 != 0)) {
    return 1;
  }
  if (uVar7 == 2) {
    if (param_2 == (ushort)(param_1[1] ^ param_1[5])) {
      return 0;
    }
  }
  else if (uVar7 == 3) {
    iVar2 = FUN_0002ea84(param_1[1] ^ param_1[5],param_2,param_3);
    if (iVar2 == 0) {
      return 0;
    }
    if (((&DAT_00557be8)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x400) != 0) {
      return 0;
    }
    if (((param_2 != (ushort)(param_1[1] ^ param_1[5])) &&
        ((&DAT_00557bdb)[param_3 * 0x18 + (param_2 & 1) * 0xd88] == '\0')) &&
       ((param_4 & 0xe000000) != 0)) {
      return 0;
    }
  }
  else if ((uVar7 == 1) && (param_2 != (ushort)(param_1[1] ^ param_1[5]))) {
    return 0;
  }
  if ((param_4 & 4) == 0) {
    if (((param_4 & 8) != 0) && ((&DAT_00557bdb)[param_3 * 0x18 + (param_2 & 1) * 0xd88] != '\0')) {
      return 0;
    }
  }
  else if ((&DAT_00557bdb)[param_3 * 0x18 + (param_2 & 1) * 0xd88] == '\0') {
    return 0;
  }
  if ((param_4 & 0x80) == 0) {
    if (((param_4 & 0x100) != 0) &&
       ((&DAT_00557bda)[param_3 * 0x18 + (param_2 & 1) * 0xd88] == '\0')) {
      return 0;
    }
  }
  else if ((&DAT_00557bda)[param_3 * 0x18 + (param_2 & 1) * 0xd88] != '\0') {
    return 0;
  }
  uVar7 = param_4 & 0x70;
  if (uVar7 == 0x30) {
    if (0xb < (int)param_3) {
      return 0;
    }
    if (((int)param_3 < 5) && (iVar2 = FUN_0001a464(param_2,param_3), iVar2 == 0)) {
      return 0;
    }
    if ((*(char *)((int)(&DAT_00557bd4 + (param_2 & 1) * 0x362 + param_3 * 6) + 7) != '\0') &&
       (iVar2 = FUN_004dabd0((&DAT_00557bd4)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x3fff),
       iVar2 == 0)) {
      return 0;
    }
    uVar4 = (&DAT_00557be4)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x200;
joined_r0x00086494:
    if (uVar4 != 0) {
      return 0;
    }
  }
  else if (uVar7 < 0x31) {
    if (uVar7 == 0x10) {
      if (4 < (int)param_3) {
        return 0;
      }
    }
    else if (uVar7 == 0x20) {
      if (0xc < (int)param_3) {
        return 0;
      }
      if (((int)param_3 < 5) && (iVar2 = FUN_0001a464(param_2,param_3), iVar2 == 0)) {
        return 0;
      }
      if ((*(char *)((int)(&DAT_00557bd4 + (param_2 & 1) * 0x362 + param_3 * 6) + 7) != '\0') &&
         (((&DAT_00557be4)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x200) == 0)) {
        uVar4 = FUN_004dabd0((&DAT_00557bd4)[(param_2 & 1) * 0x362 + param_3 * 6] & 0x3fff);
        goto joined_r0x00086494;
      }
    }
  }
  else if (uVar7 == 0x50) {
    if ((int)param_3 < 5) {
      return 0;
    }
    if (9 < (int)param_3) {
      return 0;
    }
  }
  else if (uVar7 == 0x60) {
    if (1 < param_3 - 10) {
      return 0;
    }
  }
  else if (uVar7 == 0x40) {
    if (0xc < (int)param_3) {
      return 0;
    }
    if (((int)param_3 < 5) && (iVar2 = FUN_0001a464(param_2,param_3), iVar2 == 0)) {
      return 0;
    }
  }
  uStack_40 = param_2 & 1;
  puVar9 = &DAT_00557bd4 + uStack_40 * 0x362 + param_3 * 6;
  iVar2 = -((int)(param_4 << 0x15) >> 0x1f);
  if ((*puVar9 & 0x3fff) == 0) {
    return 0;
  }
  if ((iVar2 != 0) && (iVar3 = FUN_00031470(param_1,param_2,param_3), iVar3 == 0)) {
    return 0;
  }
  if ((param_4 & 0x1000) == 0) {
    if ((param_4 & 0x2000) != 0) {
      iVar2 = FUN_00032498(param_1[1] ^ param_1[5],param_2,param_3,*param_1);
      goto joined_r0x000864cc;
    }
  }
  else {
    if (((DAT_00556f60 < 1) && ((param_4 & 0x800) == 0)) &&
       (iVar2 = FUN_0003441c(param_1,param_2,param_3,iVar2), iVar2 == 0)) {
      return 0;
    }
    if (((param_4 & 0x2000) != 0) && (param_1[7] == 0)) {
      iVar2 = FUN_0004ad78(param_1[1] ^ param_1[5]);
joined_r0x000864cc:
      if (iVar2 == 0) {
        return 0;
      }
    }
  }
  if ((param_4 & 0x4000) != 0) {
    iVar2 = FUN_00032408(param_2,param_3);
    if (iVar2 == 0) {
      return 0;
    }
    iVar2 = FUN_0004b09c(param_2,uVar7 == 0x10);
    if (iVar2 == 0) {
      return 0;
    }
    iVar2 = FUN_0004b4d4(param_2,1 << (param_3 + param_2 * 0x10 & 0x1f));
    param_4 = param_4 | 0x800;
    if (iVar2 == 0) {
      return 0;
    }
  }
  if ((param_4 & 0x8000) != 0) {
    iVar2 = FUN_00032408(param_2,param_3);
    if (iVar2 == 0) {
      return 0;
    }
    iVar2 = FUN_0004bf90(param_2,1 << (param_3 + param_2 * 0x10 & 0x1f));
    param_4 = param_4 | 0x800;
    if (iVar2 == 0) {
      return 0;
    }
  }
  if ((param_4 & 0x10000) != 0) {
    if ((ushort)param_1[4] - 1 < 2) {
      iVar2 = FUN_0007daac(param_1);
      if (iVar2 == 0) {
        sVar1 = param_1[7];
        goto LAB_00085f44;
      }
      iVar2 = FUN_000b9b00(param_1);
      if (iVar2 != 0) {
        sVar1 = param_1[7];
        goto LAB_00085f44;
      }
LAB_000862ec:
      uVar6 = 0;
    }
    else {
      sVar1 = param_1[7];
LAB_00085f44:
      uVar6 = 1;
      if (sVar1 != 0) goto LAB_000862ec;
    }
    iVar2 = FUN_0002d520(param_2,param_3,uVar6);
    if (iVar2 == 0) {
      return 0;
    }
  }
  if (((param_4 & 0x20000) != 0) &&
     (((*puVar9 & 0x3fffffff) >> 0x16) * 2 - ((int)(*puVar9 << 0x11) >> 0x1f) ==
      (uint)(ushort)param_1[0xb])) {
    return 0;
  }
  if (((((param_4 & 0x40000) != 0) && (DAT_00556f60 < 1)) && ((param_4 & 0x800) == 0)) &&
     (iVar2 = FUN_0002d290(param_2,param_3), iVar2 == 0)) {
    return 0;
  }
  if ((param_4 & 0x180000) != 0) {
    if ((((param_4 & 0x100000) != 0) || (iVar2 = FUN_004dac10(*puVar9 & 0x3fff), iVar2 != 0)) &&
       (iVar2 = FUN_00032590(param_2,param_3), iVar2 == 0)) {
      return 0;
    }
    iVar2 = DAT_00556e0c;
    if ((int)param_3 < 5) {
      uVar7 = (&DAT_00557be8)[uStack_40 * 0x362 + param_3 * 6] & 0x400;
    }
    else {
      if (((&DAT_00557be4)[uStack_40 * 0x362 + param_3 * 6] & 4) != 0) {
        return 0;
      }
      if (((((uint)(&DAT_00557be4)[uStack_40 * 0x362 + param_3 * 6] >> 1 |
            (uint)(&DAT_00557be8)[uStack_40 * 0x362 + param_3 * 6] >> 5) & 1) != 0) &&
         (-1 < DAT_00556e0c + -1)) {
        iVar8 = 0;
        iVar3 = (DAT_00556e0c + -1) * 0x38;
        do {
          iVar8 = iVar8 + 1;
          if (((param_2 == *(ushort *)((int)&DAT_00556a8a + iVar3)) &&
              (param_3 == *(ushort *)((int)&DAT_00556a8c + iVar3))) &&
             (iVar5 = FUN_0007f984(), iVar5 != 0)) {
            return 0;
          }
          iVar3 = iVar3 + -0x38;
        } while (iVar2 != iVar8);
      }
      if ((param_4 & 0x80000) == 0) goto LAB_00086038;
      uVar7 = FUN_000277b8(param_2,param_3,0xe7c);
    }
    if (uVar7 != 0) {
      return 0;
    }
  }
LAB_00086038:
  if ((((param_4 & 0x800) == 0) && ((param_4 & 3) != 3)) &&
     (((int)param_3 < 5 &&
      ((DAT_00556f60 < 1 && (iVar2 = FUN_000310b8(param_1,param_2,param_3), iVar2 != 0)))))) {
    return 0;
  }
  if (((param_4 & 0x200000) != 0) && (param_1[7] == 0)) {
    iVar2 = 2;
    if (*param_1 != 0x13fc) {
      iVar2 = 1;
    }
    if (param_2 == (ushort)param_1[1]) {
      iVar3 = FUN_0002c080(param_2);
      if (iVar2 <= iVar3) goto LAB_000860b8;
      iVar3 = FUN_0002be4c(param_2,param_3);
      if (iVar3 == 0) {
        return 0;
      }
      if (4 < (int)param_3) {
        return 0;
      }
      iVar3 = FUN_0002bf38(param_1[1],1);
    }
    else {
      iVar3 = FUN_0002bf38((uint)(ushort)param_1[1],0x100);
    }
    if (iVar3 < iVar2) {
      return 0;
    }
  }
LAB_000860b8:
  if (((param_4 & 0x400000) != 0) &&
     (((&DAT_00557be8)[uStack_40 * 0x362 + param_3 * 6] & 0x200) == 0)) {
    return 0;
  }
  if ((param_4 & 0x800000) != 0) {
    if (4 < (int)param_3) {
      return 0;
    }
    if (((&DAT_00557be8)[uStack_40 * 0x362 + param_3 * 6] & 0x20) != 0) {
      return 0;
    }
    iVar2 = FUN_001aafb0(param_2,param_3);
    if (iVar2 == 0) {
      return 0;
    }
  }
  if ((param_4 & 0x1000000) != 0) {
    if (4 < (int)param_3) {
      return 0;
    }
    iVar2 = FUN_0003b3e0(param_2,param_3);
    if (iVar2 == 0) {
      return 0;
    }
  }
  param_4 = param_4 & 0xe000000;
  if (param_4 == 0) {
    return 1;
  }
  if (param_4 == 0x6000000) {
    iVar2 = FUN_00039880(param_2,param_3,0);
  }
  else if (param_4 < 0x6000001) {
    if (param_4 != 0x2000000) {
      if (param_4 != 0x4000000) {
        return 1;
      }
      iVar2 = FUN_004dab88(*puVar9 & 0x3fff);
      if (iVar2 != 0) {
        return 0;
      }
      return 1;
    }
    uVar6 = FUN_0001be14(param_2,param_3);
    iVar2 = FUN_004dab80(uVar6,0);
  }
  else {
    if (param_4 == 0xa000000) {
      iVar2 = FUN_0003b3bc(param_2,param_3);
      if (iVar2 < 1) {
        return 1;
      }
      return 0;
    }
    if (param_4 == 0xc000000) {
      iVar2 = FUN_0003b3e0(param_2,param_3);
      if (-1 < iVar2) {
        return 1;
      }
      return 0;
    }
    if (param_4 != 0x8000000) {
      return 1;
    }
    iVar2 = FUN_0003a37c(param_2,param_3,0);
  }
  if (iVar2 == 0) {
    return 0;
  }
  return 1;
}


//==== 0x4bd38 -> FUN_0004bd38@0004bd38

bool FUN_0004bd38(uint param_1,uint param_2)

{
  int iVar1;
  
  param_1 = param_2 >> 0x1f ^ param_1;
  if (DAT_0055b0f4 != 0) {
    iVar1 = FUN_000280ec(1 - param_1,0x178b,0xffffffff);
    if (iVar1 != 0) {
      return false;
    }
    if (DAT_0055b0f4 != 0) goto LAB_0004bd9c;
  }
  iVar1 = FUN_00010eb0(param_1,0xd,0x1885,0);
  if (iVar1 != 0) {
    return false;
  }
LAB_0004bd9c:
  iVar1 = FUN_0000ee14(0,0xd,0x243f,1);
  if (iVar1 != 0) {
    return false;
  }
  if (-1 < (int)param_2) {
    return param_2 <= (uint)(&DAT_00557ba4)[(param_1 & 1) * 0x362];
  }
  return -param_2 <= (uint)(&DAT_00557ba4)[(param_1 & 1) * 0x362];
}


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


//==== 0x7e220 -> FUN_0007e220@0007e220

uint FUN_0007e220(int param_1)

{
  int iVar1;
  
  if (*(short *)(param_1 + 0x1a) == 0) {
    return 0;
  }
  iVar1 = FUN_004dad68(*(undefined2 *)(param_1 + 0x38));
  if (iVar1 == 0) {
    return (uint)*(ushort *)(param_1 + 0x38);
  }
  iVar1 = FUN_0016f770(param_1 + 0x38);
  return (&DAT_005596d4)[iVar1 * 2] & 0x3fff;
}


