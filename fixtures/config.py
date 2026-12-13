import os

#URL base da API
URL_BASE = 'https://api.frankfurter.dev/v2/rates'


#Pastas utilizadas
CURRENT_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER_DATA_FILE = os.path.join(CURRENT_FOLDER,'data/storage')
FOLDER_PROCESSED_FILE = os.path.join(CURRENT_FOLDER, 'data/processed')
SAVE_DATA = os.path.join(FOLDER_DATA_FILE, 'taxa_cambio_bitcoin.json')
SAVE_FILE = os.path.join(FOLDER_PROCESSED_FILE, 'taxa_cambio_bitcoin.txt')

#Conexao com o SGBD
DRIVER_DB = '{ODBC Driver 17 for SQL Server}' #Driver do SGBD que será utilizado
SERVER_DB = r'ROBSON\SQLEXPRESS' # Instance do SGBD
DATABASE = 'DataCambio' # Nome do Database

EXEC_PROCEDURE = [
    'exec DataCambio.raw.sp_BaseCotaBitcoin',
    'exec DataCambio.stg.sp_TransformandoDadosCambioBitcoin',
    ]