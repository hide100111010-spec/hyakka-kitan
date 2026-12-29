#!/bin/bash
# 流行データのネット将棋とAI同士の欄を作り直す（約45分）。使い方: bash update.sh /path/to/trend.json
# Lishogiは公式APIの決まりに従い、同時に1接続だけ使う。棋譜と利用者名は配布物に入れない
set -e
H=$(cd "$(dirname "$0")"; pwd); mkdir -p /home/claude/li /home/claude/fg/x
cp "$H"/{sen,net,mk,crawl,ai}.py "$H"/{old,cal}.json /home/claude/li/; cp "$H/fg.py" /home/claude/fg/
python3 -c "import py7zr" 2>/dev/null || pip install -q py7zr numpy --break-system-packages
Y=$(TZ=Asia/Tokyo date +%Y); [ "$(TZ=Asia/Tokyo date +%-m)" -le 2 ] && Y=$((Y-1))   # 1〜2月は前年の1年分を使う
echo $Y > /home/claude/fg/year
( cd /home/claude/fg; rm -rf x/*; curl -fsS -m 900 -o a.7z https://wdoor.c.u-tokyo.ac.jp/shogi/archive/wdoor$Y.7z && python3 -c "import py7zr;py7zr.SevenZipFile('a.7z').extractall('x')" && python3 fg.py && python3 /home/claude/li/ai.py; rm -rf x/* a.7z )
cd /home/claude/li; python3 crawl.py ${SEC:-2400} > crawl.log 2>&1; python3 net.py; python3 mk.py "$1"
