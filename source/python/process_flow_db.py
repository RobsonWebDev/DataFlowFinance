from fixtures.config import SERVER_DB, DRIVER_DB, DATABASE, EXEC_PROCEDURE
import pyodbc

def execute_process_db():

    print('Iniciando conexão ao Banco')
    
    conn = pyodbc.connect(
        f'DRIVER={DRIVER_DB};'
        f'SERVER={SERVER_DB};'
        f'DATABASE={DATABASE};'
        'Trusted_Connection=yes;'
    )

    print('Iniciando processo de execução de procedures')

    cursor = conn.cursor()
   
    for procedure in EXEC_PROCEDURE:
        try:
            

            print(f'Executando procedure: {procedure}')
            cursor.execute(procedure)
            conn.commit()

        except Exception as e:
            conn.rollback()

            print(f'Procedure: {procedure}, Erro: {e}')
            raise

    print('Processo de execução de Procedures encerrada')

    cursor.close()
    conn.close()