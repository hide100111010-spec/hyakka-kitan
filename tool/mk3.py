import json,sys
C=json.load(open('jobs/clothes.json'));it=[]
for a in sys.argv[2:]:
    for i,s in enumerate('mf'):
        it.append(dict(id=f'you-{s}-{a}',refs=[f'out/you-{s}-norm'],prompt=f'''お手本の画像の人物の、衣装を着せ替えた立ち絵を描いてください。
【変えないもの】顔、表情、目、髪型と髪の色、頭の大きさ、頭の位置と角度は、お手本と完全に同じ。絵柄、線、塗り、画面の中の人物の大きさと、縦長の構図も同じ。
【変えるもの】首から下の服と、腕と手のしぐさだけ。赤いお守り袋と藍色の羽織は描かない。
・新しい衣装：{C[a][i]}
・ゲームの特別な衣装らしく、布の質感、刺しゅう、金具まで丁寧で豪華に描く
・腰の下まで入れる。袖や飾りや持ち物を、左右の端で切らない
・服は首元からきちんと着ていて、胸元、肩、腹、脚の肌を見せない。体の線を強調しない
・指は5本で自然に
・背景は一面の明るい緑（#00FF00）だけ。影、模様、床、ぼけた光を描かない。人物や服に緑の光を映さず、衣装に明るい緑は使わない
・文字、将棋の駒、札、枠は描かない（衣装の説明にあるものを除く）'''))
json.dump(dict(name=sys.argv[1],model='gemini-nano-banana-2.1',ratio='3:4',size='2K',items=it),open('jobs/now.json','w'),ensure_ascii=False,indent=1)
