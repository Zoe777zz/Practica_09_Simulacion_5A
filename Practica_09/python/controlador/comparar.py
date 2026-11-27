import csv, math
from pathlib import Path

def comparar():
    lineas=[]
    for nombre in ('muestras','resumen'):
        with open(f'resultados/python/{nombre}.csv') as a, open(f'resultados/java/{nombre}.csv') as b:
            x,y=list(csv.DictReader(a)),list(csv.DictReader(b))
        assert len(x)==len(y) and len(x)>0
        for i,(p,q) in enumerate(zip(x,y)):
            assert p.keys()==q.keys()
            for k in p:
                igual=p[k]==q[k] if k=='propuesta' else math.isclose(float(p[k]),float(q[k]),abs_tol=1e-10,rel_tol=1e-10)
                assert igual, (nombre,i,k,p[k],q[k])
        lineas.append(f'{nombre}: {len(x)} filas coinciden (tolerancia 1e-10).')
    mensaje='\n'.join(lineas)+'\n'; Path('resultados/comparacion.txt').write_text(mensaje);print(mensaje)
if __name__=='__main__': comparar()
