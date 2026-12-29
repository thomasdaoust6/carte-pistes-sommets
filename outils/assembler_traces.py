"""Réunit les tracés t_*.json (produits par coller_traces.py) dans site/traces.json. Usage : assembler_traces.py DOSSIER"""
import json,sys,os
D={'ss':(2156,815),'mh':(1375,1080),'ol':(1375,1077),'ga':(1604,1078),'ed':(1376,1080)}
o={m:{'w':w,'h':h,**json.load(open(f'{sys.argv[1]}/t_{m}.json'))} for m,(w,h) in D.items()}
json.dump(o,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site','traces.json'),'w'),ensure_ascii=False,separators=(',',':'))
