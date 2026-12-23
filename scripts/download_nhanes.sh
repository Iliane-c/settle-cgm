#!/bin/bash
# Download the NHANES files needed by modules 8 to 22 into data/nhanes/.
# Usage, from the settle-cgm folder:  bash scripts/download_nhanes.sh
# Safe to run again: files already there are skipped.

SURVEY=${SURVEY:-https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public}
DEATHS=${DEATHS:-https://ftp.cdc.gov/pub/health_statistics/NCHs/datalinkage/linked_mortality}
TARGET=${TARGET:-"$(cd "$(dirname "$0")/.." && pwd)/data/nhanes"}
mkdir -p "$TARGET"

# The 2021-2023 cycle is kept for confirmation: only with "bash scripts/download_nhanes.sh confirm", after registration
CONFIRM=""
[ "$1" = confirm ] && CONFIRM="2021 L DEMO_L GHB_L GLU_L INS_L BMX_L DIQ_L"
missing=0

# get URL FILE START: keep the file only if it begins with START (the site can answer with a web page instead)
get() {
  [ -s "$TARGET/$2" ] && return
  if curl -fsSL --retry 3 -o "$TARGET/$2.part" "$1" && head -c 40 "$TARGET/$2.part" | grep -qE "$3"; then
    mv "$TARGET/$2.part" "$TARGET/$2"; echo "ok       $2"
  else
    rm -f "$TARGET/$2.part"; echo "MISSING  $2"; missing=$((missing + 1))
  fi
}

# First year of the cycle, its letter, then the files (insulin has its own file from 2013).
while read -r year letter files; do
  [ -z "$year" ] && continue
  for file in $files; do
    get "$SURVEY/$year/DataFiles/$file.xpt" "$file.xpt" "^HEADER RECORD"
  done
  [ "$letter" = L ] || get "$DEATHS/NHANES_${year}_$((year + 1))_MORT_2019_PUBLIC.dat" "deaths_$year.dat" "^ *[0-9]+"
done <<LIST
$CONFIRM
2005 D DEMO_D GHB_D GLU_D OGTT_D BMX_D DIQ_D SMQ_D BPX_D OPXRET_D
2007 E DEMO_E GHB_E GLU_E OGTT_E BMX_E DIQ_E SMQ_E BPX_E OPXRET_E
2009 F DEMO_F GHB_F GLU_F OGTT_F BMX_F DIQ_F SMQ_F
2011 G DEMO_G GHB_G GLU_G OGTT_G BMX_G DIQ_G SMQ_G
2013 H DEMO_H GHB_H GLU_H INS_H OGTT_H BMX_H DIQ_H SMQ_H
2015 I DEMO_I GHB_I GLU_I INS_I OGTT_I BMX_I DIQ_I SMQ_I
2017 J DEMO_J GHB_J GLU_J INS_J BMX_J DIQ_J SMQ_J
LIST

echo
[ "$missing" -eq 0 ] && echo "All files are in $TARGET" || echo "$missing file(s) missing. Run the same command again."
