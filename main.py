import json,os,re
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent woohoo beside game'.split()))
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
def s(c):
 m=c['message'];w={x.lower()for x in W(m)if len(x)>2};r=[]
 for h in c['history']:
  if h[:6]=='user: ':
   t=h[6:]
   if any(len(x)>2 and x.lower()in w for x in W(t)):r+=[n for n in N(t)if n not in r]
 t='i remember '+' '.join(r)if r else'i am here for you'
 p=f"{c['name']}, {M[c['mood']]}, {t}."
 l=[h[11:]for h in c['history']if h[:11]=='companion: ']
 if l and[w.lower()for w in W(p)]==[w.lower()for w in W(l[-1])]:p=p[:-1]+', again.'
 e=[];u=[]
 for n in N(m):
  if u and len('mentioned '+' and '.join(u+[n]))>100:e.append('mentioned '+' and '.join(u));u=[n]
  else:u.append(n)
 if u:e.append('mentioned '+' and '.join(u))
 return{'reply':p,'remember':e}
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(o,exist_ok=True)
for f in os.listdir(i):
 if f.endswith('.in'):
  c=json.load(open(os.path.join(i,f),encoding='utf-8'))
  open(os.path.join(o,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps(s(c),ensure_ascii=False)+'\n')
