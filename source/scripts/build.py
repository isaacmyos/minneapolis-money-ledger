#!/usr/bin/env python3
"""Assemble public/index.html from src/ and public/data.json."""
import json,subprocess
import pathlib
B=str(pathlib.Path(__file__).resolve().parent.parent)+'/'   # source/
ROOT=str(pathlib.Path(__file__).resolve().parent.parent.parent)+'/'   # repo root (served)
subprocess.run(['python3',B+'scripts/build_data.py'],check=True)
NAME='Minneapolis Money Ledger'
D=json.load(open(ROOT+'data.json'))
t=open(B+'src/template.html').read()
css=open(B+'src/base.css').read()+'\n'+open(B+'src/extra.css').read()
t=t.replace('__CSS__',css).replace('__CONTENT__',open(B+'src/content.js').read()).replace('__DATA__',json.dumps(D,separators=(',',':')))
t=t.replace('__NAME__',NAME).replace('__ASOFTEXT__',D['asofText'])
open(ROOT+'index.html','w').write(t)
print('index.html',len(t))
