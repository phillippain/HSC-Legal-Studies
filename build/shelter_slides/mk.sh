#!/bin/bash
# usage: mk.sh N "Name" fragment
set -e
N=$1; NAME=$2; FR=$3; F="Shelter Slide Set $N $NAME (2027 edition)"
python3 assemble.py "$N" "$NAME" "$N" "$FR" "build$N.js"
node "build$N.js" "$F.pptx" | tail -1
python3 /mnt/skills/public/pptx/scripts/office/validate.py "$F.pptx" | tail -1
python3 /mnt/skills/public/pptx/scripts/office/soffice.py --headless --convert-to pdf "$F.pptx" >/dev/null 2>&1
rm -f s$N-*.jpg; pdftoppm -jpeg -r 50 "$F.pdf" s$N
python3 - "$N" <<'P'
import sys,glob
from PIL import Image
n=sys.argv[1]; fs=sorted(glob.glob(f's{n}-*.jpg')); w,h=Image.open(fs[0]).size
for k in range(0,len(fs),12):
    sh=Image.new('RGB',(w*3,h*4),'white')
    for i,f in enumerate(fs[k:k+12]): sh.paste(Image.open(f),((i%3)*w,(i//3)*h))
    sh.save(f'g{n}-{k//12}.jpg',quality=80)
print(len(fs),'slides')
P
