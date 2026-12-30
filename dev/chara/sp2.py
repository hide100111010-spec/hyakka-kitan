mx=lambda a,b,t:'#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(1,3,5))
def ki(k,p,pc,eri,ob,cd,obp='kikko',**e):return('kimono',dict(BASE=k[0],ERI=eri,HAN='#fffdf8',LIN=mx(eri,'#a04858',.4),OBI=ob,CORD=cd),{0:(p,k,pc,e),1:(obp,[ob]*2,mx(ob,'#ffe9b0',.55),{},True)},{})
def ha(k,p,pc,inn,lace,ob,cd,**e):return('haori',dict(BASE=inn,ERI=e.pop('eri',inn),HAN='#fffdf8',HAO=k[0],LACE=lace,LIN=mx(ob,'#803040',.3),OBI=ob,CORD=cd),{0:(p,k,pc,{'f1':'#ffffff',**e}),1:('kikko',[ob]*2,mx(ob,'#fff0c0',.5),{},True)},{})
def ar(pl,la,ba,eri='#e8e0cc',go='#f2c650'):return('armor',dict(BASE=ba,PLATE=pl,LACE=la,ERI=eri,GOLD=go),{},{})
def ni(k,eri,la,sc,ob):return('ninja',dict(BASE=k,ERI=eri,HAN='#d8d4e4',LACE=la,SCARF=sc,OBI=ob,CORD='#ffffff'),{1:('sj',[ob]*2,'#ffffff30',{},True)},{})
def ge(b,tx={},**c):
    import gear;c0,o=gear.P[b];return('gear',{**c0,**c},tx,{**o,**({9:1} if tx else {})})
S2={
# 覚醒
'x_kohaku':ha(['#ffbe52','#e2702a'],'asa','#fff6d0b0','#fff6e0','#3f8a5a','#2f7a52','#ffffff'),
'x_ritsu':('gaku',dict(BASE='#223449',ERI='#223449',GOLD='#ffd24a'),{0:('reiso',['#2a4058','#142234'],'#fff',{})},{}),
'x_mio':ge('g_stage',BASE='#f2f8ff',OBI='#4aa4ff',TIE='#2a62e0',ERI='#4aa4ff',GLOW='#7af0ff',GOLD='#dfe8ff'),
'x_dai':ar('#f0642a','#fff2d8','#3a1810','#ffe9c0'),
'x_suzu':ki(['#4cc08a','#17664a'],'kiku','#ffffff','#fff4d0','#c8324a','#ffe070',f1='#ffffff',f2='#ffd86a',lf='#0f4a34'),
'x_souta2':ha(['#6a4a30','#2e1c12'],'kin','#f0cc7a90','#f4ead2','#c89a4a','#7a1f2a','#ffe9b0'),
'x_nene':ge('g_neko',BASE='#3a3048',HAO='#3a3048',LIN='#ff9dc4',FRL='#ff9dc4',SHIRT='#fff0f6',GOLD='#ffd45a'),
'x_kaito':ha(['#2f8ed0','#0f3a78'],'nami','#ffffff9c','#f2f8ff','#e8f4ff','#0f2f5c','#ffd86a'),
'x_shiori':ge('g_madou',{0:('hoshi',['#1c5a5c','#0c3036'],'#fff0b0',{})},BASE='#2a6a6e',HAO='#1c5a5c',LIN='#7adcc8',OBI='#8a5a2a',ERI='#0f3a40',GLOW='#a0fff0'),
'x_taiga2':ge('g_bouken',HAO='#e88a2a',LIN='#5a2a10',OBI='#3a2418',BTN='#2a1810',GLOW='#ffd040'),
'x_ayame':ki(['#5a3aa8','#1e1244'],'kiku','#ffffff','#f0e4ff','#c8a040','#ff9ad0',f1='#e8d8ff',f2='#a878f0',lf='#3a7a6a'),
'x_ren':('suit',dict(BASE='#2c1c40',ERI='#e8c25a',TIE='#e8c25a'),{0:('shima',['#34224c','#1a0f28'],'#ffffff14',{})},{1:1,2:1}),
'x_hinata2':ki(['#8a1230','#2c0416'],'hanabi','#fff','#ffe070','#1c1a3a','#ffd040'),
'x_yukine':ha(['#e8f6ff','#8cbcec'],'yuki','#ffffff','#ffffff','#5a8ad0','#6a9ad8','#ffffff'),
'x_kagari':ni('#3c1420','#ff8a3a','#ff9a5a','#ff6a1a','#c8300c'),
'x_chitose':ge('g_stage',BASE='#fff0f2',OBI='#a81840',TIE='#c81e4c',ERI='#a81840',GLOW='#ff9ab8',GOLD='#f0c050'),
'x_goro2':ha(['#2c5644','#10261e'],'tsuta','#e8cc78','#f4ecd8','#c89a3a','#c89a3a','#fff'),
'x_luna':ge('g_kidou',BASE='#2a1a48',PLATE='#f4ecff',GLOW='#ff6ae0',BTN='#4a2c78',LIN='#2a1a48'),
'x_ibuki':ni('#e8f4ec','#2f8a62','#d0eadc','#1f9a6a','#1f6a4a'),
'x_kurenai':ha(['#c81a2c','#4c0612'],'kujaku','#ffc850','#fff0d8','#f0b840','#2a0a14','#ffe9a0'),
'x_shizuku':ki(['#fdfeff','#c8dcf4'],'tsuru','#8ab4e0','#d8303a','#d8303a','#ffe070',f1='#ffffff',f2='#2a3a5c'),
'x_genbu':ar('#1a3430','#48e0b0','#101c1c','#c8f0e0'),
'x_kitsune':ha(['#fff4dc','#f0b850'],'momiji','#e0501cb0','#fffaf0','#d8402a','#c8281c','#d8281c'),
'x_aoi2':ha(['#26307c','#080c2c'],'tsuki','#fff','#eef0ff','#d8dcf4','#8a94d0','#ffffff'),
'x_ginga':ge('g_madou',{0:('hoshi',['#fbfaff','#c8ccf4'],'#8a6af0',{})},BASE='#ece8ff',HAO='#fbfaff',LIN='#6a4ae0',OBI='#6a4ae0',ERI='#4a34b0',GLOW='#7ae0ff',GOLD='#f6cc4a'),
'x_ouka':ha(['#ffe2ec','#f08ab4'],'sakura','#ffffff','#fffafc','#e8b840','#a8245c','#ffe070'),
'x_raijin':ha(['#3a2470','#120830'],'inazuma','#ffd84a','#ffe9a0','#ffc83a','#ffc83a','#ffffff',f1='#a87aff'),
'x_mirai':ge('g_kidou',BASE='#e9edf8',PLATE='#ffffff',GLOW='#ffc23a',BTN='#c8a24a',LIN='#dfe4f4'),
'x_mei':ge('g_maid',BASE='#6a1230',TIE='#ffd05a',BTN='#ffd05a',FRL='#fff6e8',SHIRT='#fffaf2'),
# 季節
'm_12':ki(['#3a5a9c','#101c48'],'yuki','#ffffff','#f4f8ff','#c8324a','#ffffff'),
'm_01':ha(['#e0302c','#8a0c1a'],'tsuru','#ffd86a','#fff8e8','#f0c040','#f0c040','#ffffff',f2='#3a0a14'),
'm_02':ki(['#2c2440','#120c20'],'ume','#ffffff90','#f4c8d4','#b8324a','#ffe070'),
'm_03':ki(['#ffe6ee','#ff9cb8'],'mari','#ffffff','#c8325a','#3f9a6a','#ffe070'),
'm_04':ha(['#8ad0f0','#f0b0d0'],'sakura','#ffffff','#fffafc','#e87aa8','#e86a9a','#ffffff'),
'm_05':ha(['#2a9a6a','#0c4a54'],'uroko','#ffffff48','#f6fff4','#ffd84a','#2a4aa8','#ffd84a'),
'm_06':ki(['#e4ecff','#a8b8ec'],'ajisai','#ffffff','#5a4ab0','#3a3a80','#ffffff'),
'm_07':ki(['#1e2a80','#080a30'],'hoshi','#fff4b0','#ffd86a','#c84a9a','#aef0ff'),
'm_08':ki(['#d8f2fc','#7cc4ea'],'kingyo','#ffffff','#e8383a','#e8383a','#ffffff'),
'm_09':ha(['#4a3a7c','#1a1238'],'tsuki','#fff','#fff4d8','#f0c850','#c88a2a','#ffffff'),
'm_10':ki(['#a8281c','#4a0c10'],'momiji','#ffc04a','#ffe9b0','#2a4a3a','#ffd040'),
'm_11':ki(['#fff0c8','#e8b048'],'kiku','#ffffff','#7a1f3a','#5a2a5a','#ffffff',f1='#ffffff',f2='#f0a020',lf='#4a7a4a')}
S2.update({
'x_tenshi':ge('g_kishi',BASE='#fff8ec',PLATE='#ffffff',GOLD='#f2c24a',OBI='#8ac8f0',LIN='#8ac8f0',GLOW='#8ae8ff',HAO='#ffffff'),
't_tenshi':ge('g_madou',{0:('hoshi',['#ffffff','#fff0d0'],'#f0c050',{})},BASE='#fff6e4',HAO='#ffffff',LIN='#ffd27a',OBI='#6ab8f0',ERI='#e8b84a',GLOW='#7ae0ff',GOLD='#f6cc4a'),
't_koakuma':ge('g_stage',BASE='#f8e4f0',OBI='#3a1030',TIE='#ff3a8a',ERI='#3a1030',GLOW='#ff7ac0',GOLD='#e8a0c8'),
'x_koakuma':ki(['#6a0a3a','#14040e'],'kiku','#ffb0d8','#ff5aa0','#1a0a18','#ff9ad0',f1='#ff4a8a',f2='#ffd0e4',lf='#3a1a4a'),
't_usagi':ki(['#ffdcea','#ff9cc2'],'sakura','#ffffff','#fffafc','#c83a6a','#ffe070',f1='#ffffff'),
'x_usagi':ha(['#3a3a80','#12103a'],'tsuki','#ffffff','#fff0f6','#ffb4d2','#e86a9a','#ffffff'),
't_ryu':ha(['#1a5ab0','#081c50'],'uroko','#8af0ff50','#f0fbff','#e8c050','#0c2a5c','#ffe070'),
'x_ryu':ar('#1c62b0','#c8f6ff','#0a1a34','#e8f6ff'),
't_karasu':ni('#24202e','#6a3ae0','#4a4460','#5a2ad0','#3a2a6a'),
'x_karasu':ha(['#4a2a90','#0c0818'],'inazuma','#d8b8ff','#e8dcff','#c8a040','#8a1a3a','#ffe9a0',f1='#a87aff')})
