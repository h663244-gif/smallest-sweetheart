import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda w:w!='I'and w[0].isupper()
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input';O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
f=[x for x in os.listdir(I)if x[-3:]=='.in'][0]
c=json.load(open(I+'/'+f,'rb'))
m=c['message'];g={w.lower()for w in W(m)if 2<len(w)};R=[]
for h in c['history']:
 l=W(h[6:])
 if h[0]=='u'and any(2<len(w)and w.lower()in g for w in l):R+=[w for w in l if N(w)and w not in R]
r="Oh %s, %s! I remember %s. Tell me more, I'm here."%(c['name'],M[c['mood']],' '.join(R))
e=[w for w in W(m)if N(w)]
while e[10:]:e[9:]=[' '.join(e[9:])]
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
