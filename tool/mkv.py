import json,sys
v=json.load(open('jobs/voices.json'));L=sys.argv[1:] or list(v)
it=[dict(id=k,voice=v[k][0],style='日本語のアニメの声優のような、短い掛け声。'+v[k][1]+'。1つずつ区切って、間を空けて読む',text='\n<short pause>\n'.join(x.strip() for x in v[k][2].split('|'))) for k in L]
json.dump(dict(kind='say',name='voice',model='gemini-3.8-flash-lite-tts',max=45,items=it),open('jobs/now.json','w'),ensure_ascii=False,indent=1)
