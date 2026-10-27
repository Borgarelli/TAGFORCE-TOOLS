#!/bin/sh
out=$1; shift
GHIDRA_MAXMEM=4G ~/tools/ghidra_12.1.4_PUBLIC/support/analyzeHeadless ~/projetos/tagforce-tools/re/ghidra duel -process rel_DuelEng.prx -noanalysis -scriptPath ~/projetos/tagforce-tools/re/ghs -postScript Decomp.java "$out" "$@" > "$out.log" 2>&1
echo "rc=$? $(grep -c '^//====' "$out") funções"
