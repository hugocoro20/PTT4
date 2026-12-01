import openpyxl,sys,collections,json,math
ws=openpyxl.load_workbook(sys.argv[1],data_only=True).active
cur=None;unit=None;rows=[];gloc={}
for r in ws.iter_rows(min_row=9,max_row=390):
    b=r[1].value
    if isinstance(b,str) and r[2].value is None and not b.startswith(('SUBTOTAL','TOTAL')): cur=b; continue
    if isinstance(b,str) and b.startswith('SUBTOTAL'):
        v=[x.value or 0 for x in r[3:7]]
        if 'UNITARIA' in b: unit=(cur,v)
        else:
            mult=round(sum(v)/sum(unit[1])) if unit and unit[0]==cur and sum(unit[1]) else 1
            gloc[cur]=(r[10].value,mult); unit=None
        continue
    if isinstance(b,(int,float)):
        rows.append(dict(g=cur,d=str(r[2].value),v=[x.value if isinstance(x.value,(int,float)) else 0 for x in r[3:7]],s=r[7].value,loc=r[10].value,tag=str(r[8].value)))
LOCMAP={'1. EDIFICIO ANEJO':'CCI-01A','2. SALA DE FRÍO':'CCI-01B','3. SALA AT':'CCI-01C','4. SALA TRAFOS':'CCI-01D','5. PLANTA PRIMERA':'CCI-01E','EXISTENTE':'CCI-01F'}
cu=collections.defaultdict(lambda:[0]*5); grp=collections.OrderedDict(); st=collections.Counter()
for x in rows:
    L,m=gloc.get(x['g'],(None,1)); l=x['loc'] or L or 'EXISTENTE'
    v=[a*m for a in x['v']]+[0]; d=x['d']
    if x['s']=='Alarma': st['alarm']+=sum(v); continue
    if x['g'].startswith('CIRCUITO') and ('M/P. Bombas primario' in d or 'ecuperación' in d and 'M/P' in d):
        st['dup']+=sum(v); continue
    if d.startswith('Estado M/P') and v[0]: v[1]+=v[0]; st['retip']+=v[0]; v[0]=0
    if d.startswith('Orden M/P') and v[2]: v[3]+=v[2]; st['retip']+=v[2]; v[2]=0
    if d.startswith('Contador de energía') and v[0]: v[4]+=6*v[0]; st['cont']+=v[0]; v[0]=0
    new = not x['g'].startswith('ENFRIADORA')
    if d.startswith('Estado M/P') and 'omba' in d and new: v[4]+=6*v[1]; st['vfd']+=v[1]
    c=LOCMAP[l]
    for i in range(5): cu[c][i]+=v[i]
    g=grp.setdefault(x['g'],[0]*5)
    for i in range(5): g[i]+=v[i]
# panels
PAN={'AEROTERMIA (AE-1 A AE-14)':(14,66,'CCI-01D'),'BOMBAS DE CALOR MT (5 uds. De MT-1 a MT-5)':(5,36,'CCI-01B'),'BOMBAS DE CALOR AT (3 uds. De AT-1 a AT-3)':(3,36,'CCI-01C'),'ENFRIADORA REFRIGERADA POR AGUA (EI-1 a EI-6)':(6,42,'CCI-01F'),'ENFRIADORA REFRIGERADA POR AGUA (EX-1 a EX-4)':(4,42,'CCI-01F')}
for g,(n,k,c) in PAN.items(): grp[g][4]+=n*k; cu[c][4]+=n*k
for g,v in grp.items(): print(f"{g[:60]:60s}",v)
tot=[sum(v[i] for v in cu.values()) for i in range(5)]
print('TOT',tot,'fis',sum(tot[:4]),st)
def size(v):
    uio=math.ceil((v[0]+v[2])*1.3/16); di=math.ceil(v[1]*1.3/16); do=math.ceil(v[3]*1.3/8)
    return uio,di,do,math.ceil((uio+di+do)/12)
for c in sorted(cu): v=cu[c]; print(c,v,'fis',sum(v[:4]),'mod',size(v))
json.dump(dict(cu=cu,grp=grp,st=st),open('prod2.json','w'),ensure_ascii=False)
