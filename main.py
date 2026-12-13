from source.python.data_flow_finance import TaxaCambio
from source.python.process_flow_db import execute_process_db

def workflow():
    TaxaCambio().executar()
    execute_process_db()

if __name__=='__main__':
    workflow()