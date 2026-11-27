package modelo;
import java.util.*;
public class Aceptacion {
    public record Fila(int potencia, String propuesta, int n, int indice, double x, double u, double ratio, int aceptado) {}
    public record Resultado(List<Fila> filas, double m, int aceptados) {}
    public static Resultado simular(int n,int p,String propuesta,long semilla) {
        if(n<=0 || (p!=1 && p!=2) || !(propuesta.equals("uniforme") || propuesta.equals("triangular"))) throw new IllegalArgumentException("Parametros invalidos");
        boolean uniforme=propuesta.equals("uniforme");
        double m=uniforme?p+1:(p+1)/2.0;
        GeneradorLCG rng=new GeneradorLCG(semilla);
        List<Fila> filas=new ArrayList<>(); int a=0;
        for(int i=1;i<=n;i++) {
            double v=rng.uniforme(),u=rng.uniforme(),x=uniforme?v:Math.sqrt(v);
            double f=(p+1)*Math.pow(x,p),g=uniforme?1:2*x,ratio=f/(m*g);
            int aceptado=u<=ratio?1:0; a+=aceptado;
            filas.add(new Fila(p,propuesta,n,i,x,u,ratio,aceptado));
        }
        return new Resultado(filas,m,a);
    }
}
