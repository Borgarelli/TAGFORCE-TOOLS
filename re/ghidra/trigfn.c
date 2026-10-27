//==== 0x183650 -> FUN_00183650@00183650

/* WARNING: Removing unreachable block (ram,0x00181b60) */
/* WARNING: Removing unreachable block (ram,0x00181b84) */
/* WARNING: Removing unreachable block (ram,0x00181b7c) */
/* WARNING: Removing unreachable block (ram,0x00181af0) */
/* WARNING: Removing unreachable block (ram,0x00181b00) */
/* WARNING: Removing unreachable block (ram,0x00181b08) */
/* WARNING: Removing unreachable block (ram,0x00181b18) */
/* WARNING: Removing unreachable block (ram,0x001818c4) */
/* WARNING: Removing unreachable block (ram,0x00181920) */
/* WARNING: Removing unreachable block (ram,0x00181928) */
/* WARNING: Removing unreachable block (ram,0x0018192c) */
/* WARNING: Removing unreachable block (ram,0x00181b3c) */
/* WARNING: Removing unreachable block (ram,0x00181b20) */
/* WARNING: Removing unreachable block (ram,0x00181b2c) */
/* WARNING: Removing unreachable block (ram,0x00181b34) */
/* WARNING: Removing unreachable block (ram,0x00181abc) */
/* WARNING: Removing unreachable block (ram,0x00181ac4) */
/* WARNING: Removing unreachable block (ram,0x00181ae8) */
/* WARNING: Removing unreachable block (ram,0x00181ae0) */
/* WARNING: Removing unreachable block (ram,0x00181a78) */
/* WARNING: Removing unreachable block (ram,0x00181a94) */

int FUN_00183650(undefined2 *param_1,uint param_2)

{
  undefined2 uVar1;
  uint uVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  int iVar6;
  uint uVar7;
  uint uVar8;
  int iVar9;
  int iStack_50;
  
  uVar1 = *param_1;
  uVar2 = FUN_00181300(*(undefined4 *)(param_1 + 4),0,0x1c,0,0);
  if (DAT_0055b624 == (uint *)0x0) {
    iVar9 = (&DAT_00557ba4)[(param_2 & 1) * 0x362];
    if ((((uVar2 & 0x1800) != 0) && (iVar3 = FUN_000489a0(param_2), iVar3 == 0)) ||
       (iVar3 = 0, iVar9 < 1)) {
      return 0;
    }
    iStack_50 = 0;
    do {
      uVar7 = (&DAT_00557f04)[(param_2 & 1) * 0x362 + iVar3];
      uVar8 = uVar7 & 0x3fff;
      iVar4 = FUN_00181368(param_2,uVar1,uVar8,
                           ((uVar7 & 0x3fffffff) >> 0x16) * 2 - ((int)(uVar7 << 0x11) >> 0x1f),uVar2
                          );
      if (iVar4 != 0) {
        iVar4 = FUN_00181400(param_2,0xf,&DAT_00557f04 + (param_2 & 1) * 0x362 + iVar3,uVar2);
        iVar5 = FUN_0018170c(uVar8,uVar2);
        iVar6 = FUN_00181790(uVar8,uVar2);
        if ((iVar6 != 0) || (iVar5 != 0 || iVar4 != 0)) {
          if ((uVar2 & 1) == 0) {
            FUN_001811c0(param_2,0xf,iVar3);
          }
          iStack_50 = iStack_50 + 1;
        }
      }
      iVar3 = iVar3 + 1;
    } while (iVar9 != iVar3);
  }
  else {
    *DAT_0055b624 = uVar2;
    iStack_50 = 0;
  }
  return iStack_50;
}


//==== 0x183670 -> FUN_00183670@00183670

void FUN_00183670(ushort *param_1,undefined4 param_2,uint param_3)

{
  uint uVar1;
  uint auStack_20 [4];
  
  uVar1 = (uint)(short)param_1[1];
  auStack_20[0] = uVar1;
  if (((int)uVar1 < 1) && (auStack_20[0] = param_3, uVar1 != 0)) {
    auStack_20[0] = (uint)*param_1;
    FUN_00181814(param_2,auStack_20[0],FUN_00182dc0,auStack_20,*(undefined4 *)(param_1 + 4),0);
    return;
  }
  FUN_00181814(param_2,*param_1,FUN_00182dc0,auStack_20,*(undefined4 *)(param_1 + 4),0);
  return;
}


//==== 0x18d244 -> FUN_0018d244@0018d244

void FUN_0018d244(undefined2 *param_1,undefined4 param_2)

{
  int local_20 [4];
  
  local_20[0] = (int)(short)param_1[1];
  FUN_00181814(param_2,*param_1,FUN_00182f2c,local_20,*(undefined4 *)(param_1 + 4),0);
  return;
}


//==== 0x1835a4 -> FUN_001835a4@001835a4

/* WARNING: Removing unreachable block (ram,0x00181b20) */
/* WARNING: Removing unreachable block (ram,0x00181b2c) */
/* WARNING: Removing unreachable block (ram,0x00181b34) */
/* WARNING: Removing unreachable block (ram,0x00181ac4) */
/* WARNING: Removing unreachable block (ram,0x00181b08) */
/* WARNING: Removing unreachable block (ram,0x00181b18) */
/* WARNING: Removing unreachable block (ram,0x001818c4) */
/* WARNING: Removing unreachable block (ram,0x00181920) */
/* WARNING: Removing unreachable block (ram,0x00181928) */
/* WARNING: Removing unreachable block (ram,0x0018192c) */
/* WARNING: Removing unreachable block (ram,0x00181a14) */
/* WARNING: Removing unreachable block (ram,0x00181b60) */
/* WARNING: Removing unreachable block (ram,0x00181b84) */
/* WARNING: Removing unreachable block (ram,0x00181b7c) */
/* WARNING: Removing unreachable block (ram,0x00181a1c) */
/* WARNING: Removing unreachable block (ram,0x00181a24) */
/* WARNING: Removing unreachable block (ram,0x00181af0) */
/* WARNING: Removing unreachable block (ram,0x00181b00) */
/* WARNING: Removing unreachable block (ram,0x00181abc) */
/* WARNING: Removing unreachable block (ram,0x00181a78) */
/* WARNING: Removing unreachable block (ram,0x00181a94) */

int FUN_001835a4(undefined2 *param_1,uint param_2)

{
  undefined2 uVar1;
  bool bVar2;
  uint uVar3;
  int iVar4;
  int iVar5;
  uint uVar6;
  int iVar7;
  int iVar8;
  int iStack_50;
  
  uVar1 = *param_1;
  uVar3 = FUN_00181300(*(undefined4 *)(param_1 + 4),4,0x1c,0,0);
  if (DAT_0055b624 == (uint *)0x0) {
    iVar8 = (&DAT_00557ba4)[(param_2 & 1) * 0x362];
    iVar4 = FUN_000489a0(param_2);
    if ((iVar4 == 0) || (iVar4 = 0, iVar8 < 1)) {
      return 0;
    }
    iStack_50 = 0;
    do {
      uVar6 = (&DAT_00557f04)[(param_2 & 1) * 0x362 + iVar4];
      iVar7 = ((uVar6 & 0x3fffffff) >> 0x16) * 2 - ((int)(uVar6 << 0x11) >> 0x1f);
      uVar6 = uVar6 & 0x3fff;
      iVar5 = FUN_00181368(param_2,uVar1,uVar6,iVar7,uVar3);
      if (iVar5 != 0) {
        iVar5 = FUN_00181400(param_2,0xf,&DAT_00557f04 + (param_2 & 1) * 0x362 + iVar4,uVar3);
        if (iVar5 == 0) {
          bVar2 = false;
        }
        else {
          iVar5 = FUN_0004ad4c(param_2,param_2,uVar6,iVar7,0xf,1);
          bVar2 = iVar5 != 0;
        }
        iVar5 = FUN_0018170c(uVar6,uVar3);
        if (iVar5 != 0) {
          bVar2 = true;
        }
        iVar5 = FUN_00181790(uVar6,uVar3);
        if ((iVar5 != 0) || (bVar2)) {
          if ((uVar3 & 1) == 0) {
            FUN_001811c0(param_2,0xf,iVar4);
          }
          iStack_50 = iStack_50 + 1;
        }
      }
      iVar4 = iVar4 + 1;
    } while (iVar8 != iVar4);
  }
  else {
    *DAT_0055b624 = uVar3;
    iStack_50 = 0;
  }
  return iStack_50;
}


