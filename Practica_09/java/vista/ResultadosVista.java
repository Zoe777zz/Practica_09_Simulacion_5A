package vista;
import modelo.Aceptacion.*;
import java.nio.file.*;
import java.io.*;
import java.util.*;
public class ResultadosVista {
    public static void guardar(List<Resultado> resultados) throws IOException {
        Path dir=Path.of("resultados/java"); Files.createDirectories(dir);
        try(var muestras=Files.newBufferedWriter(dir.resolve("muestras.csv")); var resumen=Files.newBufferedWriter(dir.resolve("resumen.csv"))) {
            muestras.write("potencia,propuesta,n,indice,x,u,ratio,aceptado\n");
            resumen.write("potencia,propuesta,n,aceptados,rechazados,eficiencia,m,teorica,error_pp\n");
            for(var r:resultados) {
                for(var f:r.filas()) muestras.write(String.format(Locale.ROOT,"%d,%s,%d,%d,%.17g,%.17g,%.17g,%d%n",f.potencia(),f.propuesta(),f.n(),f.indice(),f.x(),f.u(),f.ratio(),f.aceptado()));
                var f=r.filas().get(0); int n=f.n(),a=r.aceptados(); double e=100.0*a/n,t=100/r.m();
                resumen.write(String.format(Locale.ROOT,"%d,%s,%d,%d,%d,%.15g,%.15g,%.15g,%.15g%n",f.potencia(),f.propuesta(),n,a,n-a,e,r.m(),t,Math.abs(e-t)));
                System.out.printf(Locale.ROOT,"p=%d %s N=%d A=%d R=%d E=%.2f%%%n",f.potencia(),f.propuesta(),n,a,n-a,e);
            }
        }
    }
}
