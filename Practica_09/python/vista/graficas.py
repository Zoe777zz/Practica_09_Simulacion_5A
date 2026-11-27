from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import beta

def graficar(muestras, resumen):
    ruta=Path('resultados/graficas'); ruta.mkdir(parents=True,exist_ok=True)
    x=np.linspace(0,1,300)
    def cerrar(fig,nombre):
        fig.tight_layout(); fig.savefig(ruta/nombre,dpi=150); plt.close(fig)
    fig,ax=plt.subplots(1,3,figsize=(11,3.4),sharey=True)
    for a,n in zip(ax,[1000,5000,10000]):
        datos=[f[4] for f in muestras if f[:3]==(1,'uniforme',n) and f[-1]]
        a.hist(datos,bins=20,range=(0,1),density=True,alpha=.65,label='Aceptados'); a.plot(x,beta.pdf(x,2,1),label='f(x)=2x'); a.set(title=f'N={n}',xlabel='x',ylabel='Densidad'); a.legend(fontsize=8)
    cerrar(fig,'01_histogramas.png')
    fig,a=plt.subplots(figsize=(7,3.6))
    for estado,etiqueta in [(0,'Rechazados'),(1,'Aceptados')]:
        d=[f for f in muestras if f[:3]==(1,'uniforme',1000) and f[-1]==estado]
        a.scatter([f[4] for f in d],[f[5] for f in d],s=8,alpha=.55,label=etiqueta)
    a.plot(x,x,color='black',label='U=X');a.set(xlabel='Candidato X',ylabel='Uniforme U',title='Region de aceptacion: N=1000');a.legend();cerrar(fig,'02_aceptacion.png')
    fig,a=plt.subplots(figsize=(7,3.4))
    d=[f for f in resumen if f[:2]==(1,'uniforme')];a.plot([f[2] for f in d],[f[5] for f in d],'o-',label='Experimental');a.axhline(50,linestyle='--',label='Teorica');a.set(xlabel='Candidatos',ylabel='Eficiencia (%)',title='Eficiencia del metodo',ylim=(0,100));a.legend();cerrar(fig,'03_eficiencia.png')
    fig,ax=plt.subplots(1,2,figsize=(9,3.5))
    for a,p in zip(ax,[1,2]):
        for g in ['uniforme','triangular']:
            datos=[f[4] for f in muestras if f[:3]==(p,g,10000) and f[-1]]
            a.hist(datos,bins=20,range=(0,1),density=True,histtype='step',linewidth=1.5,label=g)
        a.plot(x,beta.pdf(x,p+1,1),'k--',label='Objetivo');a.set(title=f'f(x)={p+1}x^{p}',xlabel='x',ylabel='Densidad');a.legend(fontsize=8)
    cerrar(fig,'04_propuestas.png')
