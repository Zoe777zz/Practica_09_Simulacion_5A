from modelo.aceptacion import simular, resumir
from vista.resultados import guardar
from vista.graficas import graficar

def ejecutar():
    muestras, resumen = [], []
    for p,g,n in [(1,'uniforme',n) for n in (1000,5000,10000)]+[(2,'uniforme',10000),(1,'triangular',10000),(2,'triangular',10000)]:
        filas,m=simular(n,p,g); muestras.extend(filas); resumen.append(resumir(filas,m))
    guardar(muestras,resumen); graficar(muestras,resumen)
