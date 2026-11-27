# Practica 09 - Aceptacion-rechazo de Von Neumann

Simulacion | UNL | Python y Java | Arquitectura MVC y principio KISS.

La guia solicita Python para f(x)=2x, g(x)=1 y N=1000, 5000, 10000. Tambien incluye f(x)=3x^2. Java replica el experimento; adicionalmente se compara g(x)=2x para estudiar la influencia de la propuesta. Todas las densidades tienen soporte [0,1].

## 1. Instalar requisitos en Ubuntu

```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip openjdk-17-jdk
python3 --version
java -version
javac -version
```

## 2. Clonar desde GitHub

El repositorio debe estar publicado previamente. Sustituye TU_USUARIO por tu usuario real y ajusta el nombre si es distinto.

```bash
mkdir -p ~/Documentos
cd ~/Documentos
git clone https://github.com/TU_USUARIO/Practica_09_Aceptacion_Rechazo.git
cd Practica_09_Aceptacion_Rechazo
```

## 3. Crear entorno virtual e instalar dependencias

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

No uses sudo pip. Si abres otra terminal, vuelve a activar .venv desde la raiz del proyecto.

## 4. Ejecutar todo

```bash
bash scripts/ejecutar_todo.sh
```

El script ejecuta Python, compila y ejecuta Java, compara todos los datos y ejecuta las pruebas. Los resultados se regeneran en resultados/.

## 5. Ejecutar por separado

Python (desde la raiz, con .venv activo):

```bash
python3 python/main.py
```

Java:

```bash
mkdir -p build
javac -d build $(find java -name '*.java')
java -cp build Main
```

Comparar y probar:

```bash
python3 python/controlador/comparar.py
python3 -m unittest discover -s pruebas -v
```

## 6. Estructura MVC

```text
python/
  modelo/aceptacion.py
  controlador/simulacion.py
  controlador/comparar.py
  vista/resultados.py
  vista/graficas.py
  main.py
java/
  modelo/GeneradorLCG.java
  modelo/Aceptacion.java
  controlador/SimulacionControlador.java
  vista/ResultadosVista.java
  Main.java
scripts/ejecutar_todo.sh
pruebas/test_modelo.py
requirements.txt
resultados/
  python/muestras.csv, resumen.csv
  java/muestras.csv, resumen.csv
  graficas/ (4 PNG)
  comparacion.txt
```

Modelo: genera uniformes, candidatos y calcula aceptacion. Controlador: organiza seis escenarios. Vista: exporta CSV, imprime resumen y, en Python, genera graficas. Main inicia el controlador. Java no requiere dependencias externas.

## 7. Parametros y resultados

Semilla 2026, LCG de 32 bits compartido entre lenguajes. Se reinicia la semilla por escenario para comparar con numeros comunes; las corridas de diferente N son prefijos, no replicas independientes. N es el numero de candidatos, no el de aceptados. El criterio general es U <= f(X)/(M*g(X)). Para g uniforme: M=2 o 3; para g triangular: M=1 o 1.5. Eficiencia teorica=100/M. El error se expresa en puntos porcentuales. El LCG es didactico, no criptografico.

Solo cuatro CSV: muestras (cada candidato, U, razon, indicador de aceptacion) y resumen (conteos, eficiencia, M, teoria, error) por lenguaje. Las cuatro graficas muestran histogramas normalizados, puntos aceptados/rechazados, eficiencia y efecto de la propuesta. Se usa SciPy para la densidad Beta(p+1,1), equivalente a (p+1)*x^p.

Para abrir las graficas en Ubuntu:

```bash
xdg-open resultados/graficas/01_histogramas.png
```

## 8. Publicar inicialmente en GitHub

Crea un repositorio vacio llamado Practica_09_Aceptacion_Rechazo en GitHub (sin README inicial). Desde la carpeta local del codigo:

```bash
git init
git add .
git commit -m "Practica 09 aceptacion rechazo MVC"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/Practica_09_Aceptacion_Rechazo.git
git push -u origin main
```

Si Git pide identidad: configura `git config --global user.name "Tu nombre"` y `git config --global user.email "tu correo"`. Autentica el push con un token personal o GitHub CLI; no guardes credenciales en el codigo. Si origin ya existe, usa `git remote set-url origin URL_REAL`.

## 9. Problemas comunes

- externally-managed-environment: activa .venv; no instales globalmente.
- ModuleNotFoundError: ejecuta pip install -r requirements.txt dentro de .venv.
- javac no encontrado: instala openjdk-17-jdk.
- Repository not found: comprueba URL, publicacion y permisos.
- Las graficas se guardan como PNG, no abren ventanas automaticamente.

Para salir del entorno virtual: `deactivate`.
