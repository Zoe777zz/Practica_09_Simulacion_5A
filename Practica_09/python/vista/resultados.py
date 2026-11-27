import csv
from pathlib import Path

CAB_M = 'potencia,propuesta,n,indice,x,u,ratio,aceptado'.split(',')
CAB_R = 'potencia,propuesta,n,aceptados,rechazados,eficiencia,m,teorica,error_pp'.split(',')
def guardar(muestras, resumen):
    ruta = Path('resultados/python'); ruta.mkdir(parents=True, exist_ok=True)
    for nombre, cab, filas in [('muestras',CAB_M,muestras),('resumen',CAB_R,resumen)]:
        with (ruta/(nombre+'.csv')).open('w',newline='') as f:
            w=csv.writer(f); w.writerow(cab); w.writerows(filas)
    for p,g,n,a,b,e,m,t,err in resumen:
        print(f'f(x)={(p+1)}x^{p} | {g:10s} | N={n:5d} | A={a:5d} R={b:5d} | E={e:.2f}% (teoria {t:.2f}%)')
