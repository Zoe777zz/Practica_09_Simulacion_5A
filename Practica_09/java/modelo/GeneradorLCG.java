package modelo;
public class GeneradorLCG {
    private long estado;
    public GeneradorLCG(long semilla) { estado = semilla & 0xffffffffL; }
    public double uniforme() {
        estado = (1664525L * estado + 1013904223L) & 0xffffffffL;
        return (estado + 0.5) / 4294967296.0;
    }
}
