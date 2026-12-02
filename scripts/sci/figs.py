import matplotlib, os, sys; matplotlib.use('Agg')
FIGDIR = sys.argv[1] if len(sys.argv) > 1 else 'fig'
os.makedirs(FIGDIR, exist_ok=True)
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
NAVY='#1f3f78'; BLUE='#2e6db4'; LB='#e3eef9'; OR='#f08a24'; LOR='#fde3c8'; GR='#555555'; RED='#d62728'
def fig(w=16,h=9):
    f,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,w*10); ax.set_ylim(0,h*10); ax.axis('off'); return f,ax
def box(ax,x,y,w,h,t,fc='white',ec=BLUE,fs=10,bold=False,tc=None,lw=1.4,ha='center'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.2,rounding_size=0.8",fc=fc,ec=ec,lw=lw))
    ax.text(x+(w/2 if ha=='center' else 2),y+h/2,t,ha=ha,va='center',fontsize=fs,color=tc or NAVY,fontweight='bold' if bold else 'normal',wrap=True)
def cab(ax,x,y,w,h,t,fs=10):
    box(ax,x,y,w,h,t,fc=OR,ec='#b35c00',fs=fs,bold=True,tc='white',lw=1.6)
def line(ax,xs,ys,c=GR,ls='-',lw=1.4,arrow=False):
    if arrow: ax.annotate('',xy=(xs[-1],ys[-1]),xytext=(xs[-2],ys[-2]),arrowprops=dict(arrowstyle='->',color=c,lw=lw)); ax.plot(xs[:-1]+[xs[-2]],ys[:-1]+[ys[-2]],color=c,ls=ls,lw=lw)
    else: ax.plot(xs,ys,color=c,ls=ls,lw=lw)
def legend(ax,x,y,items):
    for i,(t,c,ls) in enumerate(items):
        yy=y-i*3.2; ax.plot([x,x+8],[yy,yy],color=c,ls=ls,lw=1.6); ax.text(x+10,yy,t,va='center',fontsize=8.5,color=NAVY)
def save(f,name): f.savefig(f'{FIGDIR}/{name}.png',dpi=170,bbox_inches='tight',facecolor='white'); plt.close(f)

# F1 arquitectura
f,ax=fig(16,10)
L=[(80,'Nivel 4 · Red corporativa Aena'),(60,'Nivel 3.5 · DMZ industrial'),(37,'Nivel 2-3 · Supervisión (red de control)'),(10,'Nivel 0-1 · Campo y control')]
hs=[14,14,18,22]
for (y,t),h in zip(L,hs):
    ax.add_patch(FancyBboxPatch((3,y),118,h,boxstyle="round,pad=0.3,rounding_size=1.5",fc=LB,ec=BLUE,lw=1.2)); ax.text(6,y+h-3.5,t,fontsize=11,color=NAVY,fontweight='bold',va='center')
box(ax,45,83,30,8,'Sistemas corporativos (GMAO, gestión energética)',fs=9)
for i,t in enumerate(['Acceso remoto privilegiado','Réplica de históricos','Repositorios']): box(ax,35+i*25,63,21,7,t,fs=9)
box(ax,30,40,28,8,'Servidores SCI redundantes\n(CPD del aeropuerto)',fs=9); box(ax,64,40,26,8,'Puestos de operación',fs=9)
for i,t in enumerate(['Edificio Terminal (SCI)','SCE / SIGIDEL 4.0','Contadores de energía']): box(ax,127,72-i*11,30,8,t,fs=9)
cabs=['CCI-01A a\nCCI-01F','CCI-02','CCI-03','Armario CT']
for i,t in enumerate(cabs): cab(ax,48+i*18,13,14,11,t,fs=9)
for i,t in enumerate(['Sondas','Válvulas','Variadores','Pasarelas']): box(ax,8+i*9.5,14,8.5,7,t,fs=7.5)
line(ax,[44,44],[48,63]); line(ax,[60,60],[70,83]); line(ax,[44,44],[24,40],c=BLUE,lw=2); line(ax,[48,112],[27,27],c=BLUE,lw=2)
for i in range(4): line(ax,[55+i*18,55+i*18],[24,27],c=BLUE,lw=2)
line(ax,[90,127],[44,76],c=OR,ls='--'); line(ax,[90,127],[44,65],c=OR,ls='--'); line(ax,[90,127],[44,54],c=OR,ls='--')
legend(ax,8,6.5,[('Red de control (fibra óptica en anillo)',BLUE,'-'),('Intercambio con sistemas centrales a través de cortafuegos',OR,'--')])
ax.text(80,7,'Cortafuegos en alta disponibilidad en cada frontera de nivel',fontsize=9,color=GR)
save(f,'f1')

# F4 cadena de supervisión
f,ax=fig(16,7)
box(ax,3,30,20,24,'CAMPO\n\nSondas, válvulas,\nvariadores, paneles\nde equipos',fc=LOR,ec=OR,fs=9)
box(ax,28,30,26,24,'CUADROS DE CONTROL\n(CCI)\n\nPLC + conmutador\nindustrial',fc=LOR,ec=OR,fs=9)
ax.add_patch(plt.Circle((64,42),7,fc='white',ec=BLUE,lw=1.6)); ax.text(64,42,'Anillo de\ncontrol',ha='center',va='center',fontsize=8.5,color=NAVY)
box(ax,76,28,30,28,'CENTRO DE CABLEADO\nPRINCIPAL (CCP)\nCuarto RMS P00 PTT4\n\nConmutadores de\nagregación\nCortafuegos (x2)',fs=9)
box(ax,124,40,30,22,'CPD DEL AEROPUERTO\n\nServidores SCI\nHistorizador',fs=9)
box(ax,124,64,30,10,'DMZ industrial\nAcceso remoto (PAM), réplica',fs=8.5)
box(ax,80,4,26,14,'PUESTOS DE OPERACIÓN\n(clientes de la red de control)',fs=9)
line(ax,[23,28],[42,42],arrow=True); line(ax,[54,57],[42,42]); line(ax,[71,76],[42,42])
line(ax,[106,124],[48,48],c=BLUE,lw=2); line(ax,[106,124],[44,44],c=BLUE,lw=2,ls='--')
ax.text(108,50,'Troncal 1',fontsize=8,color=NAVY); ax.text(108,39.5,'Troncal 2 (trazado independiente)',fontsize=8,color=NAVY)
line(ax,[139,139],[62,64]); line(ax,[93,93],[18,28])
save(f,'f4')

# F5 esquema de principio producción
f,ax=fig(17,10)
prods=['Aerotermia AE-1 a AE-14','Bombas de calor MT-1 a MT-5','Bombas de calor AT-1 a AT-3','Enfriadoras EI-1 a EI-6 (existentes)','Enfriadoras EX-1 a EX-4 (existentes)','Recuperación de calor INT-1 / INT-2','Torres de refrigeración (existentes)']
for i,t in enumerate(prods): box(ax,2,86-i*12,30,8,t,fs=8.5)
ax.text(17,97,'Producción',ha='center',fontsize=11,fontweight='bold',color=NAVY); ax.text(42,97,'Bombeo primario',ha='center',fontsize=11,fontweight='bold',color=NAVY)
cols=[('Frío\n7-13 °C','#1f5fbf'),('Intermedio\n27-32 °C','#2a9d4a'),('Media T.\n43-63 °C',OR),('Alta T.\n63-83 °C',RED),('Torres\n32-38 °C','#8bc34a')]
for j,(t,c) in enumerate(cols):
    x=56+j*8; ax.add_patch(FancyBboxPatch((x,8),3,84,boxstyle='round,pad=0.2',fc=c,ec=c)); ax.text(x+1.5,96,t,ha='center',fontsize=8,color=c,fontweight='bold')
conn={0:[0,1],1:[0,1,2,4],2:[1,3,4],3:[0,4],4:[0,4],5:[1,4],6:[4]}
for i,js in conn.items():
    y=90-i*12; line(ax,[32,40],[y,y]); ax.add_patch(plt.Circle((43,y),2,fc='white',ec=GR)); ax.text(43,y,'B',ha='center',va='center',fontsize=7)
    for j in js: line(ax,[45,57.5+j*8],[y-1+0.0*j,y-1],c=GR,lw=0.9); ax.plot(57.5+j*8,y-1,'o',color=GR,ms=3)
secs=[('Frío a Dique (3+1)',0),('Frío a Facturador / Procesador (5+1)',0),('Media T. a Dique (2+1)',2),('Media T. a Facturador / Procesador (3+1)',2),('Alta T. a Dique (1+1)',3),('Alta T. a Facturador / Procesador (2+1)',3)]
ax.text(118,97,'Bombeo secundario',ha='center',fontsize=11,fontweight='bold',color=NAVY)
for k,(t,j) in enumerate(secs):
    y=84-k*12; box(ax,100,y,36,8,t,fs=8.5); line(ax,[57.5+j*8,100],[y+4,y+4],c=cols[j][1],lw=1.2)
box(ax,145,30,22,44,'TERMINAL 4\n\nDique\nFacturador\nProcesador\n\nEstaciones\nterciarias\n(sistema de edificio\nterminal existente)',fs=9)
for k in range(6): line(ax,[136,145],[88-k*12,52],c=GR,lw=0.8)
ax.text(85,3,'Control: cuadros CCI-01A a CCI-01F (PLC). Todas las bombas con variador de frecuencia. B: grupo de bombeo primario por equipo.',ha='center',fontsize=9,color=NAVY)
save(f,'f5')

# F6 cuadros producción
f,ax=fig(17,7)
ax.add_patch(FancyBboxPatch((6,48),156,10,boxstyle='round,pad=0.5,rounding_size=5',fc='none',ec=BLUE,lw=2)); ax.text(84,60,'Anillo de control (fibra óptica)',ha='center',color=BLUE,fontsize=10)
items=[('CCI-01A','Edificio anejo',['Secundarios de frío','Impulsión y retorno T4']),('CCI-01B','Sala de frío',['Bombas de calor MT-1 a MT-5','Primarios y válvulas']),('CCI-01C','Sala AT',['Bombas de calor AT-1 a AT-3','Intermedio y secundarios MT/AT']),('CCI-01D','Sala de transformadores',['Aerotermia AE-1 a AE-14','28 bombas primarias']),('CCI-01E','Planta primera',['Recuperación INT-1 / INT-2','Bombeo de recuperación']),('CCI-01F','Producción existente',['Enfriadoras EI / EX','Torres y condensación'])]
for i,(c,u,ch) in enumerate(items):
    x=8+i*26; cab(ax,x+3,36,16,12,c,fs=9); ax.text(x+11,33,u,ha='center',fontsize=8,color=GR)
    box(ax,x,18,22,7,ch[0],fs=7.5); box(ax,x,8,22,7,ch[1],fs=7.5); line(ax,[x+11,x+11],[25.4,36]); line(ax,[x+11,x+11],[15.4,17.6])
legend(ax,120,4,[('Cableado a borna',GR,'-'),('Bus de campo (BACnet, Modbus RTU)',OR,'--')])
save(f,'f6')

# F7 CCI-03
f,ax=fig(16,9)
cab(ax,68,30,22,30,'CCI-03\nPLC',fs=13); line(ax,[79,79],[60,80],c=BLUE,lw=2.5); ax.text(79,83,'Anillo de control',ha='center',color=BLUE,fontsize=10)
left=['Ventilación sala AT (2 cajas ATEX)\nmarcha / estado / térmico / orden','Extractor sala de bombeo\nedificio anejo','Setas de parada de emergencia (3)\nselector de mando','Detección de fuga de refrigerante','Condiciones exteriores (T, HR, radiación)','Paro por incendio (enclavamiento)']
for i,t in enumerate(left):
    y=78-i*13; red=i==5; box(ax,3,y,44,9,t,fs=8.5,ec=RED if red else BLUE,tc=RED if red else None); line(ax,[47,68],[y+4.5,45],c=RED if red else GR)
right=[('Climatización y ventilación existentes\n(supervisión a nivel de cuadro)',GR,'-'),('Pozo de bombeo 1+1 (saneamiento)',GR,'-'),('Central de detección existente\ny grupo de presión PCI',GR,'-'),('Central de control de accesos\ne intrusión',OR,'--'),('Megafonía de evacuación (EN 54-16)',GR,'-')]
for i,(t,c,ls) in enumerate(right):
    y=74-i*13; box(ax,110,y,46,9,t,fs=8.5); line(ax,[90,110],[45,y+4.5],c=c,ls=ls)
legend(ax,4,9,[('Cableado a borna',GR,'-'),('Comunicaciones',OR,'--'),('Enclavamiento de seguridad',RED,'-')])
save(f,'f7')

# F10 CCI-02
f,ax=fig(16,9)
for i in range(4): box(ax,2+i*12,80,10.5,7,f'CGBT {i+1}',fs=9); line(ax,[7+i*12,7+i*12],[80,76])
line(ax,[7,43],[76,76]); line(ax,[26,26],[76,74])
cab(ax,70,38,22,22,'CCI-02\nPLC',fs=13); line(ax,[81,81],[60,84],c=BLUE,lw=2.5); ax.text(100,72,'Anillo de control\n(solo lectura, sin mando)',ha='center',color=BLUE,fontsize=9.5)
left=['Interruptores generales CGBT\n(posición / disparo)','Centros de control de motores (42)','Cuadros secundarios (22)\nprotecciones','Descargadores de sobretensiones','Baterías de condensadores (4)']
for i,t in enumerate(left):
    y=66-i*12; box(ax,6,y,40,8,t,fs=8.5); line(ax,[46,70],[y+4,49])
right=['Analizadores de red\nCGBT y CCM (Modbus TCP)','SAI y cuadro de transferencia\n(SNMP / Modbus TCP)','Rectificadores 48 Vcc y 24 Vcc','Pasarelas DALI-2 del alumbrado\n(BACnet MS/TP)','Alumbrado exterior']
for i,t in enumerate(right):
    y=70-i*12; box(ax,112,y,42,8,t,fs=8.5); line(ax,[92,112],[49,y+4],c=OR if i<4 else GR,ls='--' if i<4 else '-')
legend(ax,112,12,[('Cableado a borna',GR,'-'),('Comunicaciones (Modbus TCP, SNMP, BACnet MS/TP)',OR,'--')])
save(f,'f10')
print('ok')

# F11 saneamiento
f,ax=fig(14,7)
cab(ax,62,22,18,24,'CCI-03\nPLC',fs=12); line(ax,[71,71],[46,62],c=BLUE,lw=2.5); ax.text(71,64,'Anillo de control',ha='center',color=BLUE,fontsize=10)
for i,t in enumerate(['Nivel del pozo (4-20 mA)','Boyas de nivel máximo y mínimo','Alarma de desbordamiento\n(prioridad crítica)']):
    y=52-i*15; box(ax,4,y,40,10,t,fs=9); line(ax,[44,62],[y+5,34])
box(ax,98,30,38,22,'Cuadro de maniobra del pozo\n(lógica autónoma por boya)\n\nBombas de achique 1+1\nmarcha / estado / fallo / térmico',fs=9)
line(ax,[80,98],[36,41]); line(ax,[80,98],[30,36],c=OR,ls='--')
ax.text(117,24,'Pozo de achique en la entrada a galería',ha='center',fontsize=8.5,color=GR)
legend(ax,4,8,[('Cableado a borna',GR,'-'),('Orden de marcha y paro desde el PLC',OR,'--')])
save(f,'f11')

# F13 programa
f,ax=fig(17,9)
M=35; x0=48; dx=(165-x0)/M
for m in range(1,M+1): ax.text(x0+(m-0.5)*dx,88,str(m),ha='center',fontsize=7,color=GR)
ax.text(x0-2,88,'Meses',ha='right',fontsize=8,fontweight='bold',color=NAVY)
fases=[('FASE 1. Retirada de equipos de cogeneración',1,5),('FASE 2. Movimiento de tierras',6,6),('FASE 3. Edificación y urbanización',7,16),('FASE 4. Tuberías en galerías',6,19),('FASE 5. Instalaciones del edificio y térmicas',20,31),('FASE 6. Legalización, DFO y puesta en servicio',32,35)]
sci=[('Pedido de equipos de control',1,3,OR),('Ingeniería de detalle y listado de puntos',2,6,OR),('Canalizaciones y anillo de control',20,24,OR),('Cuadros de control e instrumentación',22,28,OR),('Integración (subfase 5G)',28,29,BLUE),('Transición operativa y pruebas (subfase 5H)',30,31,BLUE),('Legalización y documentación final',32,35,BLUE)]
y=82
for t,a,b in fases:
    ax.text(x0-2,y,t,ha='right',va='center',fontsize=8,fontweight='bold',color=NAVY); ax.add_patch(plt.Rectangle((x0+(a-1)*dx,y-1.3),(b-a+1)*dx,2.6,fc='#c9c9c9',ec='none')); y-=5
y-=2
for t,a,b,c in sci:
    ax.text(x0-2,y,t,ha='right',va='center',fontsize=8,color=NAVY); ax.add_patch(plt.Rectangle((x0+(a-1)*dx,y-1.3),(b-a+1)*dx,2.6,fc=c,ec='none')); y-=5
for xx in [x0+0*dx,x0+M*dx]: pass
legend(ax,50,8,[('Fases del programa de trabajos','#c9c9c9','-'),('Obra del sistema de control',OR,'-'),('Integración, pruebas y puesta en servicio',BLUE,'-')])
save(f,'f13')
print('ok2')

# F9 DALI
f,ax=fig(14,9)
cab(ax,58,68,18,16,'CCI-02\n(PLC)',fs=11); ax.text(80,76,'MAESTRO',fontsize=11,fontweight='bold',color=NAVY)
line(ax,[67,67],[52,68],c=OR,ls='--'); ax.text(69,60,'BACnet MS/TP',color=OR,fontsize=10,fontweight='bold')
box(ax,34,36,66,16,'',fc=LB,ec=BLUE); ax.text(67,49,'Cuadro de control de alumbrado',ha='center',fontsize=10,color=NAVY,fontweight='bold')
box(ax,56,38,22,8,'Pasarela DALI-2',fc='#fff3b0',ec='#c9a400',fs=10,bold=True)
ax.text(45,42,'ESCLAVO\ndel PLC',ha='center',fontsize=9,fontweight='bold',color=NAVY); ax.text(89,42,'MAESTRO\ndel bus DALI',ha='center',fontsize=9,fontweight='bold',color=NAVY)
line(ax,[67,67],[24,38],c=OR,ls='--'); line(ax,[10,128],[24,24],c=OR,ls='--'); ax.text(67,27,'Bus DALI (máx. 64 direcciones por línea)',ha='center',fontsize=9.5,color=NAVY,fontweight='bold')
for i in range(6):
    x=14+i*21; line(ax,[x,x],[16,24],c=OR,ls='--')
    t='Luminaria\nde emergencia' if i==4 else ('Sensor de\nluminosidad' if i==5 else 'Luminaria')
    box(ax,x-8,6,16,9,t,fs=8.5); ax.text(x,3,'Esclavo',ha='center',fontsize=8,color=NAVY)
save(f,'f9')

# F12 PCI
f,ax=fig(16,9)
box(ax,4,70,30,9,'Central de detección\n(existente, ampliada)',fs=9.5,bold=True)
box(ax,4,52,30,9,'Grupo de presión contra incendios\n(existente)',fs=9.5,bold=True)
acts=['Paro de la ventilación\nde las salas afectadas','Liberación de puertas\nde evacuación','Disparo de la megafonía\nde evacuación','Central de bomberos\ndel aeropuerto']
for i,t in enumerate(acts):
    y=80-i*11; box(ax,118,y,34,8,t,fs=9); line(ax,[34,118],[74.5,y+4],c=RED if i<3 else GR,ls='-' if i<3 else ':')
cab(ax,62,22,20,12,'CCI-03 (PLC)',fs=10); ax.text(72,19,'Solo lectura',ha='center',fontsize=8.5,color=GR)
line(ax,[19,19],[70,61]); line(ax,[19,62],[66,30],c=GR); line(ax,[19,62],[52,26],c=GR)
for i,t in enumerate(['Estado, alarma y avería\ngenerales','Alarma y avería por\nsector nuevo (2)','Presión y estado\nde bombas PCI']):
    box(ax,4+i*36,4,30,9,t,fs=8.5); line(ax,[19+i*36,72],[13,22],c=GR,lw=0.9)
legend(ax,100,22,[('Enclavamiento de seguridad cableado',RED,'-'),('Supervisión cableada',GR,'-'),('Red de seguridad',GR,':')])
save(f,'f12')
print('ok3')
