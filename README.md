# Ejercicio: Crear tu primer DAG funcional con Apache Airflow
| Autor            | Fecha        | Día |
|------------------|--------------|----------|
| **Carlos Vásquez** |21 Enero 2026 | 1| 

## 📋 Requerimientos

- **Windows 11**
- **Docker Desktop** instalado y corriendo
- **Visual Studio Code** (opcional pero recomendado)
- Conocimiento básico de grafos y workflows

## 🐳 Método con Docker (Recomendado para Windows)

### Paso 1: Instalar Docker Desktop

1. Descarga Docker Desktop desde: https://www.docker.com/products/docker-desktop/
2. Ejecuta el instalador como **Administrador**
3. Durante la instalación, acepta usar **WSL 2**
4. **Reinicia tu PC** cuando termine
5. Abre Docker Desktop y espera a que inicie completamente
6. Verifica la instalación:

```powershell
docker --version
docker-compose --version
```

### Paso 2: Crear estructura del proyecto

```powershell
# Crear carpeta del proyecto
cd Documents
mkdir airflow_docker
cd airflow_docker

# Crear carpetas necesarias
mkdir dags
mkdir logs
mkdir plugins

# Abrir en VSCode
code .
```

### Paso 3: Crear archivo docker-compose.yml

En VSCode, crea un archivo `docker-compose.yml` en la raíz del proyecto con este contenido:

```yaml
services:
  airflow:
    image: apache/airflow:2.8.1
    ports:
      - "8080:8080"
    volumes:
      - ./dags:/opt/airflow/dags
      - ./logs:/opt/airflow/logs
    environment:
      - AIRFLOW__CORE__LOAD_EXAMPLES=false
    command: standalone
```

### Paso 4: Crear tu primer DAG

En VSCode, crea el archivo `dags/mi_primer_dag.py`:

```python
"""
Mi Primer DAG en Apache Airflow
Demuestra el uso de BashOperator y PythonOperator
"""
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

def saludar():
    """Función que imprime un saludo"""
    print("¡Hola desde Airflow!")
    print(f"Ejecutado en: {datetime.now()}")
    print("Este es mi primer DAG funcionando con Docker")
    return "Saludo completado"

# Argumentos por defecto
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Definir DAG
with DAG(
    dag_id='saludo_diario',
    default_args=default_args,
    description='DAG que saluda cada día',
    schedule_interval=timedelta(days=1),  # Ejecutar diariamente
    start_date=datetime(2024, 1, 1),
    catchup=False,  # No ejecutar ejecuciones pasadas
    tags=['ejemplo', 'saludo', 'tutorial']
) as dag:

    # Tarea 1: Comando bash
    tarea_bash = BashOperator(
        task_id='tarea_bash',
        bash_command='echo "Ejecutando tarea bash a las $(date)"',
    )

    # Tarea 2: Función Python
    tarea_python = PythonOperator(
        task_id='tarea_python',
        python_callable=saludar,
    )

    # Tarea 3: Esperar (simular procesamiento)
    tarea_esperar = BashOperator(
        task_id='tarea_esperar',
        bash_command='sleep 5 && echo "Procesamiento completado"',
    )

    # Definir orden de ejecución
    tarea_bash >> tarea_python >> tarea_esperar
```

### Paso 5: Iniciar Airflow

En PowerShell, dentro de la carpeta `airflow_docker`:

```powershell
# Iniciar servicios
docker-compose up -d

# Ver logs (espera a que termine de iniciar)
docker-compose logs -f
```

**Importante:** Espera a ver el mensaje que indica que Airflow está listo (1-2 minutos).

### Paso 6: Obtener credenciales de acceso

En PowerShell:

```powershell
# Buscar la contraseña generada automáticamente
docker-compose logs | Select-String "password"
```

O crear una contraseña conocida:

```powershell
docker exec -it airflow_docker-airflow-1 airflow users create --username admin --password admin123 --firstname Admin --lastname User --role Admin --email admin@example.com
```

### Paso 7: Acceder a la interfaz web

1. Abre tu navegador
2. Ve a: **http://localhost:8080**
3. Ingresa credenciales:
   - **Usuario:** `admin`
   - **Contraseña:** La que obtuviste en el paso anterior

### Paso 8: Ejecutar tu DAG

#### Desde la interfaz web:

1. En la lista de DAGs, busca **`saludo_diario`**
2. **Activa el DAG:** Haz clic en el toggle (debe quedar azul/verde)
3. **Ejecuta manualmente:** Haz clic en el botón ▶️ (play)
4. **Ve el flujo:** Haz clic en el nombre del DAG → pestaña **"Graph"**
5. **Revisa los logs:** Haz clic en `tarea_python` → **"Log"**

#### Desde línea de comandos:

```powershell
# Activar DAG
docker exec airflow_docker-airflow-1 airflow dags unpause saludo_diario

# Ejecutar manualmente
docker exec airflow_docker-airflow-1 airflow dags trigger saludo_diario

# Ver estado
docker exec airflow_docker-airflow-1 airflow dags list-runs -d saludo_diario
```

### Paso 9: Ver resultados
![imagen](airflow.png)

En la interfaz web (http://localhost:8080):

- **Graph View:** Muestra el flujo visual de las tareas
  - 🟢 Verde = Éxito
  - 🟡 Amarillo = En ejecución  
  - 🔴 Rojo = Error
  - ⚪ Gris = Pendiente

- **Grid View:** Muestra historial de ejecuciones

- **Logs:** Haz clic en cualquier tarea → "Log" para ver la salida detallada

Deberías ver en los logs de `tarea_python`:
```
¡Hola desde Airflow!
Ejecutado en: 2026-01-21 ...
Este es mi primer DAG funcionando con Docker
```

---

## 🔧 Comandos útiles de Docker

```powershell
# Ver estado de contenedores
docker-compose ps

# Ver logs en tiempo real
docker-compose logs -f

# Ver logs de un servicio específico
docker-compose logs airflow

# Reiniciar servicios
docker-compose restart

# Detener Airflow
docker-compose down

# Detener y eliminar todo (incluyendo datos)
docker-compose down -v

# Iniciar de nuevo
docker-compose up -d
```

---

## 📚 Método Tradicional (Sin Docker)

### Instalación básica de Airflow

**Nota:** Requiere Python 3.8-3.11 (NO funciona con Python 3.13+)

```bash
# Crear entorno virtual
python -m venv airflow_env
source airflow_env/bin/activate  # Linux/Mac
# O en Windows CMD:
airflow_env\Scripts\activate.bat

# Instalar Airflow
pip install apache-airflow==2.8.1

# Inicializar base de datos
airflow db init

# Crear usuario admin
airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin123
```

### Ejecutar Airflow (Método Tradicional)

```bash
# Terminal 1: Iniciar scheduler
airflow scheduler

# Terminal 2: Iniciar webserver
airflow webserver --port 8080

# Terminal 3: Ejecutar DAG manualmente
airflow dags unpause saludo_diario
airflow dags trigger saludo_diario
```

---

## ❓ Preguntas de Verificación

### ¿Qué diferencia hay entre un DAG y un simple script de Python?

| Aspecto | Script Python | DAG de Airflow |
|---------|---------------|----------------|
| **Ejecución** | Secuencial, línea por línea | Basada en dependencias, puede ser paralela |
| **Reintentos** | Manual (try/catch) | Automático y configurable |
| **Scheduling** | Requiere cron u otra herramienta externa | Integrado (`@daily`, `@hourly`, etc.) |
| **Monitoreo** | Sin interfaz | Interfaz web completa con métricas |
| **Historial** | No guarda registro | Mantiene historial completo de ejecuciones |
| **Manejo de errores** | Manual | Sistema de alertas y recuperación automática |
| **Paralelización** | Complicado de implementar | Simple (tareas independientes se ejecutan en paralelo) |
| **Visualización** | Ninguna | Gráficos de flujo, timeline, dependencias |

**Ejemplo práctico:**

**Script Python simple:**
```python
# script.py - Se ejecuta todo secuencialmente
datos = extraer_datos()        # Si falla aquí, todo se detiene
resultado = transformar(datos)  # No hay reintentos automáticos
cargar(resultado)              # No hay historial de ejecuciones
```

**DAG de Airflow:**
```python
# Cada tarea es independiente y monitoreada
# Si transformar() falla, se reintenta automáticamente
# Múltiples tareas pueden ejecutarse en paralelo
# Hay interfaz web para ver el progreso
extraer >> transformar >> cargar
```

### ¿Por qué es importante que los DAGs no tengan ciclos?

**Los ciclos crean dependencias circulares imposibles de resolver:**

```
❌ CON CICLO (IMPOSIBLE):
A → B → C → A
¿Qué ejecutas primero? ¡No hay un punto de inicio válido!
```

```
✅ SIN CICLO (CORRECTO):
A → B → C
Orden claro: primero A, luego B, después C
```

**Problemas que causarían los ciclos:**

1. **Deadlock:** Las tareas esperarían eternamente entre sí
2. **No hay punto de inicio:** Imposible determinar por dónde empezar la ejecución
3. **Loops infinitos:** El workflow nunca terminaría, consumiendo recursos indefinidamente
4. **Imposibilidad de scheduling:** El sistema no podría marcar el DAG como "completado"
5. **Violación del modelo de datos:** Un DAG (Directed Acyclic Graph) por definición no puede tener ciclos

**Ejemplo del problema:**

```python
# ❌ ESTO NO ES PERMITIDO EN AIRFLOW
tarea_A >> tarea_B >> tarea_C >> tarea_A  # ¡Ciclo!

# ✅ ESTO SÍ ES CORRECTO
tarea_A >> tarea_B >> tarea_C  # Flujo lineal

# ✅ TAMBIÉN CORRECTO (paralelización + convergencia)
tarea_A >> [tarea_B, tarea_C] >> tarea_D
#   A
#  / \
# B   C
#  \ /
#   D
```

Un **DAG (Directed Acyclic Graph)** garantiza que:
- Siempre existe un orden topológico válido de ejecución
- Todas las tareas pueden completarse eventualmente
- El sistema puede determinar qué ejecutar y cuándo
- Es posible detectar cuándo un workflow ha terminado

---

## 🎯 Ejercicio Adicional: Crear un DAG ETL

Una vez completado el ejercicio básico, intenta crear este DAG más complejo:

```python
# dags/etl_datos.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import random

def extraer_datos():
    """Simula extracción de datos"""
    datos = [random.randint(1, 100) for _ in range(10)]
    print(f"Datos extraídos: {datos}")
    return datos

def transformar_datos(**context):
    """Simula transformación de datos"""
    ti = context['ti']
    datos = ti.xcom_pull(task_ids='extraer')
    promedio = sum(datos) / len(datos)
    print(f"Promedio calculado: {promedio}")
    return promedio

def cargar_datos(**context):
    """Simula carga de datos"""
    ti = context['ti']
    resultado = ti.xcom_pull(task_ids='transformar')
    print(f"Guardando resultado: {resultado}")
    print("¡Datos cargados exitosamente!")

with DAG(
    dag_id='etl_simple',
    description='Pipeline ETL básico',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['etl', 'ejercicio']
) as dag:

    extraer = PythonOperator(
        task_id='extraer',
        python_callable=extraer_datos,
    )

    transformar = PythonOperator(
        task_id='transformar',
        python_callable=transformar_datos,
    )

    cargar = PythonOperator(
        task_id='cargar',
        python_callable=cargar_datos,
    )

    # Pipeline ETL: Extract → Transform → Load
    extraer >> transformar >> cargar
```

---

## 🐛 Solución de Problemas

### Docker Desktop no inicia
- Verifica que la virtualización esté habilitada en la BIOS
- Abre "Servicios" de Windows → Busca "Docker Desktop Service" → Iniciar

### El DAG no aparece en la interfaz
- Verifica que el archivo `.py` esté en la carpeta `dags/`
- Espera 30 segundos (Airflow escanea cada 30 segundos)
- Ejecuta: `python dags/mi_primer_dag.py` para verificar errores de sintaxis

### Puerto 8080 ocupado
Cambia el puerto en `docker-compose.yml`:
```yaml
ports:
  - "8081:8080"  # Usar puerto 8081 en lugar de 8080
```

### Contenedor se reinicia continuamente
```powershell
# Ver logs del error
docker-compose logs airflow

# Limpiar y reiniciar
docker-compose down -v
docker-compose up -d
```

---

## 📚 Recursos Adicionales

- [Documentación oficial de Airflow](https://airflow.apache.org/docs/)
- [Mejores prácticas](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
- [Catálogo de operadores](https://airflow.apache.org/docs/apache-airflow/stable/operators-and-hooks-ref.html)
- [Tutorial interactivo](https://airflow.apache.org/docs/apache-airflow/stable/tutorial.html)

---

## ✅ Checklist de Completación

- [ ] Docker Desktop instalado y corriendo
- [ ] Proyecto `airflow_docker` creado con carpetas `dags/`, `logs/`
- [ ] Archivo `docker-compose.yml` creado
- [ ] DAG `mi_primer_dag.py` creado en carpeta `dags/`
- [ ] Servicios iniciados con `docker-compose up -d`
- [ ] Accedido exitosamente a http://localhost:8080
- [ ] DAG `saludo_diario` visible en la interfaz
- [ ] DAG activado (toggle en azul/verde)
- [ ] DAG ejecutado manualmente con botón ▶️
- [ ] Visualizado el flujo en Graph View
- [ ] Revisado logs de `tarea_python` mostrando "¡Hola desde Airflow!"
- [ ] Respondidas las preguntas de verificación

---
# Evidencia
![Test](dags.png)

