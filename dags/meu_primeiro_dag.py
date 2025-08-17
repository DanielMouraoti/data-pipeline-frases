# meu_primeiro_dag.py

from __future__ import annotations

import pendulum
from airflow.models.dag import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook

# Importa a função de scraping do seu script
from meu_scraper import extrair_dados_do_site

# Nova função para salvar os dados no banco de dados
def salvar_dados_no_banco(ti):
    # Pega os dados que a tarefa anterior retornou
    dados = ti.xcom_pull(task_ids='executar_scraper')
    
    if not dados:
        print("Nenhum dado foi retornado pela tarefa anterior.")
        return

    # Inicia a conexão com o banco de dados (já configurado no docker-compose)
    pg_hook = PostgresHook(postgres_conn_id='postgres_default', connect_args={"options": "-c client_encoding=UTF8"})
    
    # Cria a tabela se ela não existir
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS frases (
        id SERIAL PRIMARY KEY,
        frase TEXT,
        autor VARCHAR(255),
        tags TEXT,
        data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    pg_hook.run(create_table_sql)
    print("Tabela 'frases' verificada/criada.")

    # Insere os dados na tabela
    for item in dados:
        insert_sql = "INSERT INTO frases (frase, autor, tags) VALUES (%s, %s, %s);"
        pg_hook.run(insert_sql, parameters=(item['frase'], item['autor'], item['tags']))
        
    print(f"{len(dados)} registros inseridos no banco de dados.")

with DAG(
    dag_id="web_scraping_quotes",
    schedule=None,
    start_date=pendulum.datetime(2025, 1, 1, tz="UTC"),
    catchup=False,
    tags=["web_scraping", "tutorial"],
) as dag:
    
    # Tarefa 1: Executa o script de web scraping
    executar_scraper = PythonOperator(
        task_id="executar_scraper",
        python_callable=extrair_dados_do_site,
    )

    # Tarefa 2: Salva os dados no banco de dados
    salvar_dados = PythonOperator(
        task_id="salvar_dados",
        python_callable=salvar_dados_no_banco,
    )
    
    # Define a ordem das tarefas
    executar_scraper >> salvar_dados