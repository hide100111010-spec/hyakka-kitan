import json,sys
W='/home/claude/shogi/web/trend.json' if len(sys.argv)<2 else sys.argv[1]
D='/home/claude/li/'
T=json.load(open(W));N=json.load(open(D+'net.json'));A=json.load(open(D+'ai.json'));old=json.load(open(D+'old.json'))
OS=[["将棋倶楽部24の公開棋譜（GitHub）","https://github.com/tama4649/18gou_kifu"]];NS=[["Lishogi（公式の棋譜書き出し）","https://lishogi.org/"]]
nb={b['lo']:b for b in N['bands']};B=[]
for o in old:
    b=nb.get(o['lo'])
    if b and b['p']>=100 and b['n']>=600:B.append({**b,'y':N['yr'],'s':NS})
    else:B.append({**o,'y':'2022〜2023年','s':OS})
T['net']=dict(t='ネット将棋　棋力別',yr=N['yr'],n=N['n'],bands=B,src=NS,note='1人20局までで数えています。'+('今年の対局は、Lishogiで人間どうしが指したものです。海外の人もいて、点数は指し手の傾向から将棋倶楽部24の点数に換算した目安です。' if any(b['s']==NS for b in B) else '')+('' if all(b['s']==NS for b in B) else '高い点数帯は今年の対局が少ないため、将棋倶楽部24で人間がAIと指した以前の対局を使っています。'))
T['ai']['tb']=A['tb'];T['ai']['cards']=A['cards']+[c for c in T['ai']['cards'] if c[0] in('先手が大きく勝ち越す',)];T['ai']['src']=[["floodgate 2026年の棋譜","https://wdoor.c.u-tokyo.ac.jp/shogi/docs/archive"]]+[s for s in T['ai']['src'] if 'wdoor' not in s[1] and 'denryu' in s[1] or 'flamelitt' in s[1]]
if 'you' in A:T['ai']['you']=A['you']
if 'me' in A:T['ai']['me']=A['me']
json.dump(T,open(W,'w'),ensure_ascii=False,separators=(',',':'))
for b in B:print(b['lo'],b['y'],b['n'],b.get('p'),b['furi'],b['r'])
