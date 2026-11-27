from math import sqrt

class GeneradorLCG:
    def __init__(self, semilla=2026):
        self.estado = semilla % 2**32
    def uniforme(self):
        self.estado = (1664525 * self.estado + 1013904223) % 2**32
        return (self.estado + 0.5) / 2**32

def simular(n, potencia, propuesta, semilla=2026):
    if n <= 0 or potencia not in (1, 2) or propuesta not in ('uniforme', 'triangular'):
        raise ValueError('Parametros invalidos')
    # f=(p+1)*x**p; g=1 o 2*x. M es la cota ajustada.
    m = potencia + 1 if propuesta == 'uniforme' else (potencia + 1)/2
    rng = GeneradorLCG(semilla)
    filas = []
    for i in range(1, n+1):
        v, u = rng.uniforme(), rng.uniforme()
        x = v if propuesta == 'uniforme' else sqrt(v)
        f = (potencia+1)*x**potencia
        g = 1 if propuesta == 'uniforme' else 2*x
        ratio = f/(m*g)
        filas.append((potencia, propuesta, n, i, x, u, ratio, int(u <= ratio)))
    return filas, m

def resumir(filas, m):
    p, g, n = filas[0][:3]
    a = sum(f[-1] for f in filas)
    return (p,g,n,a,n-a,100*a/n,m,100/m,abs(100*a/n-100/m))
