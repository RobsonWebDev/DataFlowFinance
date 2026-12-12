import os

#URL base da API
URL_BASE = 'https://api.frankfurter.dev/v2/rates'


#Pastas utilizadas
CURRENT_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER_DATA_FILE = os.path.join(CURRENT_FOLDER,'data/storage')
FOLDER_PROCESSED_FILE = os.path.join(CURRENT_FOLDER, 'data/processed')
SAVE_DATA = os.path.join(FOLDER_DATA_FILE, 'taxa_cambio_bitcoin.json')
SAVE_FILE = os.path.join(FOLDER_PROCESSED_FILE, 'taxa_cambio_bitcoin.txt')

