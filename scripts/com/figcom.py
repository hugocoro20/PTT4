import sys, pathlib
_FIGS = pathlib.Path(__file__).resolve().parents[1] / 'sci' / 'figs.py'
sys.argv = sys.argv[:2]
exec(open(_FIGS, encoding='utf-8').read().split('# F1 arquitectura')[0])
PU='#7b3fa0'; GN='#2a9d4a'
f,ax=fig(15,10); ax.set_ylim(-9,100)
# zonas
ax.add_patch(FancyBboxPatch((2,62),146,35,boxstyle="round,pad=0.3,rounding_size=1.5",fc='#f3f3f3',ec=GR,lw=1))
ax.text(5,94,'Aeropuerto · Terminal 4 y CPD (alcance de la División TIC)',fontsize=10.5,fontweight='bold',color=NAVY)
box(ax,6,72,36,13,'Red Multiservicio (IT)\nRepartidor T4 · troncal 1 y 2',fs=9)
box(ax,56,72,38,13,'Red de seguridad física (SCSF)\nVídeo, control de accesos,\nintrusión · plataforma de vídeo',fs=9)
box(ax,108,72,36,13,'Red OT del aeropuerto\nServidores SCI · SIGIDEL\nAnillo entre centrales térmicas',fs=9)
box(ax,62,87,26,6,'PDMZ · intercambio entre redes',fs=8.5,fc=LOR,ec=OR)
for x in (24,75,126): line(ax,[x,x],[85,87.5],c=OR,ls='--')
line(ax,[24,62],[88,90],c=OR,ls='--'); line(ax,[126,88],[88,90],c=OR,ls='--')
# CCP
ax.add_patch(FancyBboxPatch((2,26),146,31,boxstyle="round,pad=0.3,rounding_size=1.5",fc=LB,ec=BLUE,lw=1.2))
ax.text(30,54,'CCP · Cuarto RMS P00 de la PTT4 (43,68 m²)',fontsize=10.5,fontweight='bold',color=NAVY)
ax.text(5,54,'',fontsize=1)
box(ax,6,30,40,19,'Armario 1 · RMS (IT)\nRepartidores de troncales\nPaneles cat. 6A\nNúcleo L3 (2) · acceso PoE+\nSAI de rack 1',fs=8.5)
box(ax,55,30,40,19,'Armario 2 · Seguridad física\nConmutadores SCSF dedicados\nCentral de intrusión\nCentral y amplificación\nde megafonía · SAI de rack 2',fs=8.5)
box(ax,104,30,40,19,'Armario 2 · Red de control (OT)\nRepartidor de anillos\nConmutadores de cierre\nde anillo · espacio para\ncortafuegos de la DTIC',fs=8.5)
for x,c in ((26,BLUE),(75,PU),(124,GN)):
    line(ax,[x,x],[49,72],c=c,lw=2.2)
for x in (75,124):
    ax.add_patch(plt.Rectangle((x-4,58.5),8,3.5,fc=RED,ec=RED)); ax.text(x+5,60.2,'FW DTIC',fontsize=7.5,color=RED,va='center')
# campo
ax.text(5,21,'Campo',fontsize=10.5,fontweight='bold',color=NAVY)
box(ax,6,4,40,14,'Tomas de puestos y telefonía IP\nSalas técnicas, edificio anejo\ny planta primera',fs=8.5)
box(ax,55,4,40,14,'17 cámaras · 2 UCA, 6 lectores\n10 detectores · 22 difusores\nde megafonía de evacuación',fs=8.5)
cab(ax,104,4,40,14,'9 cuadros de control CCI\n(CCI-01A a F, CCI-02, CCI-03,\narmario CT) en anillo',fs=8.5)
for x,c in ((26,BLUE),(75,PU),(124,GN)): line(ax,[x,x],[18,30],c=c,lw=2.2)
legend(ax,8,-2,[('Red IT (RMS)',BLUE,'-'),('Red de seguridad física (SCSF)',PU,'-')])
legend(ax,70,-2,[('Red de control (OT)',GN,'-'),('Intercambio a través de la PDMZ',OR,'--')])
save(f,'c1')
