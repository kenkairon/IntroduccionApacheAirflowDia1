"""
Mi Primer DAG en Apache Airflow
Demuestra el uso de BashOperator y PythonOperator
"""
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

# Función Python que será ejecutada por una tarea
def saludar():
    """Función que imprime un saludo"""
    print("¡Hola desde Airflow!")
    print(f"Ejecutado en: {datetime.now()}")
    print("Este es mi primer DAG funcionando con Docker")
    return "Saludo completado"

# Argumentos por defecto para todas las tareas del DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Definir el DAG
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

    # Definir orden de ejecución (dependencias)
    tarea_bash >> tarea_python >> tarea_esperar