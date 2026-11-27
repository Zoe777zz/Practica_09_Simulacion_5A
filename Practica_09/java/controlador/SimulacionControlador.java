package controlador;
import modelo.Aceptacion;
import vista.ResultadosVista;
import java.util.*;
import java.io.IOException;
public class SimulacionControlador {
    public void ejecutar() throws IOException {
        List<Aceptacion.Resultado> resultados=new ArrayList<>();
        for(int n:new int[]{1000,5000,10000}) resultados.add(Aceptacion.simular(n,1,"uniforme",2026));
        resultados.add(Aceptacion.simular(10000,2,"uniforme",2026));
        for(int p:new int[]{1,2}) resultados.add(Aceptacion.simular(10000,p,"triangular",2026));
        ResultadosVista.guardar(resultados);
    }
}
