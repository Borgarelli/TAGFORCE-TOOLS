imagebase 00000000
######## refs to 00485ae0
  from 0019b8f0 in FUN_0019b8e4@0019b8e4
  from 0019ba20 in FUN_0019b8e4@0019b8e4
  from 0019b984 in FUN_0019b8e4@0019b8e4
######## refs to 004998dc
######## refs to 0048ebf8
  from 001a9184 in FUN_001a90c4@001a90c4
######## refs to 004add60
######## refs to 004a5d30
######## refs to 0047c65c
######## refs to 00475840
  from 000a5bdc in FUN_000a5bd8@000a5bd8
//==== 0019b8e4 FUN_0019b8e4

int FUN_0019b8e4(int param_1,uint param_2,uint param_3)

{
  ushort uVar1;
  int iVar2;
  ushort *puVar3;
  int iVar4;
  uint uVar5;
  int iVar6;
  uint uVar7;
  int iVar8;
  
  iVar6 = 0;
  iVar2 = 0xaa1;
  do {
    while (iVar4 = (iVar2 + iVar6) / 2,
          (int)param_2 <= (int)(uint)(ushort)(&DAT_00485ae0)[iVar4 * 6]) {
      iVar8 = iVar6 << 2;
      iVar2 = iVar4;
      if (iVar4 <= iVar6) goto LAB_0019b974;
    }
    iVar6 = iVar4 + 1;
  } while (iVar6 < iVar2);
  iVar8 = iVar6 * 4;
LAB_0019b974:
  uVar7 = (uint)*(ushort *)((int)&DAT_00485ae0 + (iVar6 * 0x10 - iVar8));
  if (uVar7 != param_2) {
    return -1;
  }
  iVar2 = FUN_004daba8(uVar7,&DAT_0048db50,0x8e);
  uVar5 = (uint)(param_3 != 0);
  if (iVar2 != 0) goto LAB_0019b9d8;
  iVar2 = FUN_004daba8(uVar7,&DAT_0048da78,0x6c);
  uVar5 = (param_3 & 0x1fffffff) >> 0x1c;
  if (iVar2 != 0) goto LAB_0019b9d8;
  if (uVar7 == 0x2890) goto LAB_0019bbb8;
  uVar5 = param_3;
  if (0x2890 < uVar7) {
    if (uVar7 == 0x2b6e) goto LAB_0019bbf0;
    if (uVar7 < 0x2b6f) {
      if (uVar7 == 0x2a2f) goto LAB_0019b9d8;
      if (uVar7 < 0x2a30) {
        if (uVar7 < 0x291b) {
          uVar5 = param_3 >> 0x10;
          if (0x2916 < uVar7) goto LAB_0019b9d8;
          if (uVar7 != 0x28a7) {
            if (0x28a7 < uVar7) {
              if (uVar7 != 0x28cd) {
                if (uVar7 != 0x28d7) {
                  uVar5 = param_3;
                  if (uVar7 != 0x28c0) {
                    uVar5 = 0;
                  }
                  goto LAB_0019b9d8;
                }
                goto LAB_0019bcdc;
              }
              goto LAB_0019bbb8;
            }
            if (uVar7 != 0x289a) {
              if (uVar7 == 0x289b) goto LAB_0019be08;
              goto LAB_0019bb80;
            }
          }
        }
        else {
          if (uVar7 == 0x2975) {
LAB_0019bc48:
            uVar5 = 0;
            if ((DAT_00556e1c != 0) && (*(short *)(DAT_00556e1c + 0xc) != 0)) {
              uVar5 = 1;
            }
            goto LAB_0019b9d8;
          }
          if (uVar7 < 0x2976) {
            if (uVar7 == 0x2971) {
              uVar5 = 0;
              if ((DAT_00556e1c != 0) && (*(short *)(DAT_00556e1c + 6) == 0x1c)) {
                uVar5 = 1;
              }
              goto LAB_0019b9d8;
            }
            if (uVar7 != 0x2973) {
              uVar5 = 0;
              goto LAB_0019b9d8;
            }
            goto LAB_0019bdc4;
          }
          if (uVar7 == 0x29b5) goto LAB_0019bbf0;
          if (uVar7 == 0x2a0a) goto LAB_0019b9d8;
          if (uVar7 != 0x2985) {
            uVar5 = 0;
            goto LAB_0019b9d8;
          }
        }
      }
      else {
        if (uVar7 == 0x2a76) goto LAB_0019bd98;
        if (uVar7 < 0x2a77) {
          if (uVar7 == 0x2a4b) {
            uVar5 = 0;
            if (DAT_00556e1c != 0) {
              if (*(short *)(DAT_00556e1c + 0x28) == 0) {
                if (*(short *)(DAT_00556e1c + 0x2a) == 0) {
                  uVar5 = (uint)*(ushort *)(DAT_00556e1c + 0x26);
                }
                else {
                  uVar5 = *(ushort *)(DAT_00556e1c + 0x26) + 4;
                }
              }
              else {
                uVar5 = *(ushort *)(DAT_00556e1c + 0x26) + 2;
              }
            }
            goto LAB_0019b9d8;
          }
          if (uVar7 < 0x2a4c) {
            if (1 < uVar7 - 0x2a48) {
              uVar5 = 0;
              goto LAB_0019b9d8;
            }
            goto LAB_0019bd98;
          }
          if (uVar7 != 0x2a74) {
            if (0x2a74 < uVar7) goto LAB_0019bbf0;
            if (uVar7 != 0x2a72) {
              uVar5 = 0;
              goto LAB_0019b9d8;
            }
          }
        }
        else if (uVar7 != 0x2b1b) {
          if (uVar7 < 0x2b1c) {
            if (uVar7 != 0x2aa6) {
              if ((uVar7 != 0x2af5) && (uVar7 != 0x2a79)) {
                uVar5 = 0;
              }
              goto LAB_0019b9d8;
            }
            goto LAB_0019bbf0;
          }
          if (uVar7 == 0x2b53) goto LAB_0019bdc4;
          if ((uVar7 == 0x2b62) || (uVar5 = 0, uVar7 != 0x2b1c)) goto LAB_0019b9d8;
          if (param_3 >> 0x10 != 0) {
            uVar5 = 2;
            goto LAB_0019b9d8;
          }
          goto LAB_0019bc48;
        }
      }
      goto LAB_0019bd58;
    }
    if (uVar7 == 0x2cab) goto LAB_0019b9d8;
    if (0x2cab < uVar7) {
      if (uVar7 != 0x2cf4) {
        if (uVar7 < 0x2cf5) {
          if (uVar7 == 0x2ccc) goto LAB_0019b9d8;
          if (uVar7 < 0x2ccd) {
            if (uVar7 == 0x2cb4) goto LAB_0019bbf0;
            uVar5 = 0;
            if (uVar7 != 0x2cbd) goto LAB_0019b9d8;
          }
          else if ((uVar7 == 0x2cec) || ((uVar7 != 0x2cf0 && (uVar5 = 0, uVar7 != 0x2ce3))))
          goto LAB_0019b9d8;
        }
        else {
          if (uVar7 == 0x2d4b) {
            uVar5 = 0;
            if ((DAT_00556e1c != 0) && (1 < *(ushort *)(DAT_00556e1c + 0x26))) {
              uVar5 = 1;
            }
            goto LAB_0019b9d8;
          }
          if (0x2d4b < uVar7) {
            uVar5 = 0;
            if (uVar7 < 0x2d57) goto LAB_0019b9d8;
            if (0x2d58 < uVar7) {
              if (uVar7 == 0x2d59) {
                uVar5 = param_3 - 1;
              }
              goto LAB_0019b9d8;
            }
            goto LAB_0019bbb8;
          }
          if (uVar7 == 0x2d1d) goto LAB_0019bcdc;
          if ((uVar7 == 0x2d3c) || (uVar5 = 0, uVar7 != 0x2d06)) goto LAB_0019b9d8;
        }
LAB_0019be98:
        uVar5 = param_3;
        if (2 < param_3) {
          uVar5 = 2;
        }
        goto LAB_0019b9d8;
      }
      goto LAB_0019bc48;
    }
    if (uVar7 == 0x2bf8) {
      uVar5 = 0;
      if (param_3 < 3000) {
        if (param_3 == 0) {
          uVar5 = 2;
        }
        else {
          uVar5 = 1;
        }
      }
      goto LAB_0019b9d8;
    }
    if (uVar7 < 0x2bf9) {
      if (uVar7 == 0x2bb4) {
LAB_0019bd98:
        uVar5 = param_3 >> 0x10;
        goto LAB_0019b9d8;
      }
      if (uVar7 < 0x2bb5) {
        if (uVar7 != 0x2b98) {
          uVar5 = 0;
          if (uVar7 != 0x2ba9) goto LAB_0019b9d8;
          goto LAB_0019bcdc;
        }
      }
      else if (uVar7 != 0x2be1) {
        if (uVar7 == 0x2bf2) goto LAB_0019bdc4;
        uVar5 = 0;
        if (uVar7 != 0x2bc2) goto LAB_0019b9d8;
        if (DAT_00556e1c != 0) {
          if (*(short *)(DAT_00556e1c + 0x26) == 2) {
            if (*(short *)(DAT_00556e1c + 0x28) == 0) {
              uVar5 = param_3 >> 0x10;
            }
            else {
              uVar5 = 1;
            }
          }
          else {
            uVar5 = param_3 >> 0x10;
          }
          goto LAB_0019b9d8;
        }
        goto LAB_0019bd98;
      }
    }
    else {
      if (uVar7 == 0x2c56) {
LAB_0019bcdc:
        uVar5 = (uint)(param_3 != 0);
        if ((param_3 & 0x10000000) != 0) {
          uVar5 = 2;
        }
        goto LAB_0019b9d8;
      }
      if (0x2c56 < uVar7) {
        if (uVar7 == 0x2c92) goto LAB_0019be98;
        if (uVar7 != 0x2c9b) {
          if (uVar7 == 0x2c64) {
            uVar5 = param_3 >> 0x1c;
          }
          else {
            uVar5 = 0;
          }
          goto LAB_0019b9d8;
        }
LAB_0019bbb8:
        uVar5 = (uint)(param_3 == 3);
        goto LAB_0019b9d8;
      }
      if (((uVar7 != 0x2c2c) && (uVar7 != 0x2c54)) && (uVar7 != 0x2bfa)) {
        uVar5 = 0;
        goto LAB_0019b9d8;
      }
    }
LAB_0019bbf0:
    uVar5 = (uint)(param_3 == 2);
    goto LAB_0019b9d8;
  }
  if (uVar7 == 0x21bc) {
LAB_0019bc68:
    if (DAT_0055b0f4 != 5) {
      if ((param_3 & 0x10000000) == 0) {
        uVar5 = 2;
      }
      else {
        uVar5 = 1;
      }
      goto LAB_0019b9d8;
    }
LAB_0019bb80:
    uVar5 = 0;
    goto LAB_0019b9d8;
  }
  if (uVar7 < 0x21bd) {
    if (uVar7 == 0x1e5a) {
      if (param_3 < 0x10000000) {
        uVar5 = 2;
        if ((DAT_00556e1c != 0) && (uVar5 = 3, *(short *)(DAT_00556e1c + 0x20) == 0)) {
          uVar5 = 2;
        }
      }
      else {
        uVar5 = (uint)(param_3 >> 0x1c == 6);
      }
      goto LAB_0019b9d8;
    }
    if (uVar7 < 0x1e5b) {
      if (uVar7 != 0x1686) {
        if (uVar7 < 0x1687) {
          if (uVar7 == 0xd9a) goto LAB_0019b9d8;
          if (uVar7 < 0xd9b) {
            uVar5 = 0;
            if (uVar7 - 0xd8f < 2) {
              if ((param_3 & 0x10000000) == 0) {
                uVar5 = (uint)(param_1 != DAT_0055b0e0);
              }
              else {
                uVar5 = 2;
              }
            }
            goto LAB_0019b9d8;
          }
          if (uVar7 != 0xe79) {
            if (((uVar7 != 0x1522) && (uVar5 = 0, uVar7 == 0xe12)) &&
               (uVar5 = (uint)(param_3 == 2), param_3 == 1)) {
              uVar5 = 2;
            }
            goto LAB_0019b9d8;
          }
        }
        else {
          if (uVar7 == 0x1920) {
LAB_0019bee8:
            uVar5 = (uint)(param_3 != 0);
            if ((param_3 & 0x10000000) != 0) {
              uVar5 = 0;
            }
            goto LAB_0019b9d8;
          }
          if (0x1920 < uVar7) {
            if (uVar7 != 0x1cbe) {
              if (uVar7 != 0x1cd6) {
                if (uVar7 == 0x19d8) {
                  uVar5 = (uint)(param_3 != 0x1757);
                }
                else {
                  uVar5 = 0;
                }
                goto LAB_0019b9d8;
              }
LAB_0019c03c:
              uVar5 = 0;
              if ((DAT_00556e1c != 0) && (*(short *)(DAT_00556e1c + 0x22) != 0)) {
                uVar5 = 1;
              }
              goto LAB_0019b9d8;
            }
            goto LAB_0019bbf0;
          }
          if ((uVar7 == 0x1746) || (uVar5 = 0, uVar7 != 0x1895)) goto LAB_0019b9d8;
        }
LAB_0019be08:
        uVar5 = 0;
        if ((DAT_00556e1c != 0) && (*(short *)(DAT_00556e1c + 0x26) != 0)) {
          uVar5 = 1;
        }
        goto LAB_0019b9d8;
      }
    }
    else {
      if (uVar7 == 0x20cb) goto LAB_0019bc48;
      if (uVar7 < 0x20cc) {
        if (uVar7 == 0x2077) {
          uVar5 = (uint)(DAT_0055b0f4 == 0);
          goto LAB_0019b9d8;
        }
        if (uVar7 < 0x2078) {
          if (uVar7 == 0x1f06) goto LAB_0019bee8;
          uVar5 = 0;
          if (uVar7 != 0x1f6a) goto LAB_0019b9d8;
          goto LAB_0019be08;
        }
        if (uVar7 == 0x2096) goto LAB_0019c03c;
        if (uVar7 == 0x20b4) goto LAB_0019c2f4;
        if (uVar7 != 0x208a) {
          uVar5 = 0;
          goto LAB_0019b9d8;
        }
      }
      else {
        if (uVar7 == 0x214c) {
LAB_0019c2f4:
          uVar5 = (uint)(DAT_0055b0f4 != 5);
          goto LAB_0019b9d8;
        }
        if (0x214c < uVar7) {
          uVar5 = (uint)(param_3 == 3);
          if (uVar7 == 0x219a) goto LAB_0019b9d8;
          if (uVar7 != 0x219c) {
            uVar5 = 0;
            if (((uVar7 == 0x216e) && (DAT_00556e1c != 0)) && (*(short *)(DAT_00556e1c + 8) == 2)) {
              uVar5 = 1;
            }
            goto LAB_0019b9d8;
          }
          goto LAB_0019bbb8;
        }
        if (uVar7 == 0x210e) goto LAB_0019bc68;
        if (uVar7 == 0x214b) {
LAB_0019c2a4:
          uVar5 = (param_3 & 0xffff) >> 0xf;
          goto LAB_0019b9d8;
        }
        if (uVar7 != 0x20dd) {
          uVar5 = 0;
          goto LAB_0019b9d8;
        }
      }
    }
    goto LAB_0019bbf0;
  }
  if (uVar7 == 0x265d) goto LAB_0019bd58;
  if (uVar7 < 0x265e) {
    if (uVar7 != 0x2449) {
      if (uVar7 < 0x244a) {
        if (uVar7 == 0x22d6) {
LAB_0019bfe0:
          if ((DAT_00556e1c == 0) || (*(short *)(DAT_00556e1c + 8) != 2)) {
            uVar5 = (uint)(param_3 != 0);
          }
          else if (*(short *)(DAT_00556e1c + 6) == 0x26) {
            uVar5 = (uint)(param_3 != 0);
          }
          else {
            uVar5 = 2;
          }
          goto LAB_0019b9d8;
        }
        if (0x22d6 < uVar7) {
          if (uVar7 != 0x2359) {
            if (uVar7 == 0x243d) goto LAB_0019c2a4;
            uVar5 = 0;
            if (uVar7 != 0x231c) goto LAB_0019b9d8;
            goto LAB_0019bee8;
          }
          goto LAB_0019bbf0;
        }
        if (uVar7 != 0x21f7) {
          uVar5 = 0;
          if (uVar7 != 0x2280) goto LAB_0019b9d8;
          goto LAB_0019bc48;
        }
      }
      else {
        if (uVar7 == 0x2586) goto LAB_0019bfe0;
        if (uVar7 < 0x2587) {
          if (uVar7 == 0x24ad) goto LAB_0019b9d8;
          if (uVar7 == 0x2537) goto LAB_0019be98;
          if (uVar7 != 0x2476) {
            uVar5 = 0;
            goto LAB_0019b9d8;
          }
          goto LAB_0019bbb8;
        }
        if (uVar7 != 0x2613) {
          if (uVar7 == 0x2625) {
            uVar5 = (uint)((char)(param_3 >> 8) == '\x02');
          }
          else if (uVar7 != 0x259d) {
            uVar5 = 0;
          }
          goto LAB_0019b9d8;
        }
      }
      goto LAB_0019bd58;
    }
  }
  else if (uVar7 != 0x26e6) {
    if (uVar7 < 0x26e7) {
      if (uVar7 < 0x26a7) {
        if (uVar7 < 0x26a5) {
          if (uVar7 != 0x265e) {
            uVar5 = 0;
            if (uVar7 != 0x2666) goto LAB_0019b9d8;
            goto LAB_0019bee8;
          }
          goto LAB_0019bbf0;
        }
      }
      else if (uVar7 != 0x26be) {
        if (uVar7 == 0x26e4) {
          uVar5 = param_3 >> 0x1c;
        }
        else {
          uVar5 = 0;
        }
        goto LAB_0019b9d8;
      }
    }
    else {
      if (uVar7 == 0x27cd) goto LAB_0019bdc4;
      if (uVar7 < 0x27ce) {
        if (uVar7 == 0x278b) goto LAB_0019b9d8;
        if (uVar7 == 0x27a2) goto LAB_0019bc48;
        if (uVar7 != 0x273a) {
          uVar5 = 0;
          goto LAB_0019b9d8;
        }
      }
      else {
        if (uVar7 == 0x284a) goto LAB_0019be08;
        if ((uVar7 != 0x2855) && (uVar7 != 0x2825)) {
          uVar5 = 0;
          goto LAB_0019b9d8;
        }
      }
    }
LAB_0019bd58:
    uVar5 = (uint)(param_3 == 1);
    goto LAB_0019b9d8;
  }
LAB_0019bdc4:
  uVar5 = param_3 >> 0x1c;
LAB_0019b9d8:
  if (0 < iVar6) {
    if (uVar7 == (ushort)(&DAT_00485ae0)[(iVar6 + -1) * 6]) {
      puVar3 = (ushort *)(&UNK_00485ac8 + (iVar6 * 0x10 - iVar8));
      iVar2 = iVar6 + -1;
      do {
        iVar6 = iVar2;
        if (iVar6 < 1) break;
        uVar1 = *puVar3;
        puVar3 = puVar3 + -6;
        iVar2 = iVar6 + -1;
      } while (uVar1 == uVar7);
    }
  }
  iVar4 = uVar5 + iVar6;
  iVar2 = iVar6;
  if ((iVar4 < 0xaa2) && (iVar2 = iVar4, uVar7 != (ushort)(&DAT_00485ae0)[iVar4 * 6])) {
    return iVar6;
  }
  return iVar2;
}


//==== 001a90c4 FUN_001a90c4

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


//==== 000a5bd8 FUN_000a5bd8

void FUN_000a5bd8(undefined4 param_1)

{
  FUN_004dabb0(param_1,&DAT_00475840,0x27b,0xc);
  return;
}


