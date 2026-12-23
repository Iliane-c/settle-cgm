#!/bin/bash
# Download NHANES III (1988-1994) for module 12 into data/nhanes3/. About 310 MB.
# Usage, from the settle-cgm folder:  bash scripts/download_nhanes3.sh
SURVEY=${SURVEY:-https://wwwn.cdc.gov/nchs/data/nhanes3/1a}
DEATHS=${DEATHS:-https://ftp.cdc.gov/pub/health_statistics/NCHs/datalinkage/linked_mortality}
TARGET=${TARGET:-"$(cd "$(dirname "$0")/.." && pwd)/data/nhanes3"}
mkdir -p "$TARGET"
missing=0

get() {   # get URL FILE TEXT: keep the file only if its first lines match TEXT
  [ -s "$TARGET/$2" ] && return
  if curl -fL --retry 3 --progress-bar -o "$TARGET/$2.part" "$1" && head -c 3000 "$TARGET/$2.part" | grep -qiE "$3"; then
    mv "$TARGET/$2.part" "$TARGET/$2"; echo "ok       $2"
  else
    rm -f "$TARGET/$2.part"; echo "MISSING  $2"; missing=$((missing + 1))
  fi
}

for name in lab adult exam; do
  get "$SURVEY/$name.sas" "$name.sas" "FILENAME|LRECL"
  get "$SURVEY/$name.dat" "$name.dat" "^ *[0-9]+"
done
get "$DEATHS/NHANES_III_MORT_2019_PUBLIC.dat" "deaths.dat" "^ *[0-9]+"

echo
if [ "$missing" -eq 0 ]; then echo "All files are in $TARGET"; else echo "$missing file(s) missing. Run the same command again."; fi
