from datetime import datetime
from fixtures.config import FOLDER_DATA_FILE, FOLDER_PROCESSED_FILE, SAVE_DATA, SAVE_FILE, URL_BASE
import requests
import pandas as pd
import json
import os
import shutil

class TaxaCambio:

    def __init__(self):

        self.url_base = URL_BASE

        self.params = {
            "from": "2025-01-01",
            "to": datetime.now().strftime('%Y-%m-%d'),
            "base": "BTC",
            # "quotes": "BRL,EUR,GBP,USD,ETH,JPY,CNY"
        }

        self.folder_data = FOLDER_DATA_FILE
        self.folder_processed = FOLDER_PROCESSED_FILE
        self.save_data = SAVE_DATA
        self.save_file = SAVE_FILE

        self.data = None
        self.df = None

    def limpar_diretorios(self):

        for folder in [self.folder_data, self.folder_processed]:

            if os.path.exists(folder):
                shutil.rmtree(folder)

            os.makedirs(folder, exist_ok=True)

    def extrair_dados(self):

        response = requests.get(
            self.url_base,
            params=self.params,
            timeout=30
        )

        response.raise_for_status()

        self.data = response.json()

        return self.data

    def salvar_json(self):

        with open(self.save_data, 'w', encoding='utf-8') as file:
            json.dump(
                    self.data,
                    file,
                    ensure_ascii=False,
                    indent=4
            )

    def transformar_dados(self):

        self.df = pd.DataFrame(self.data)

        return self.df

    def salvar_txt(self):

        self.df.to_csv(SAVE_FILE, index=False, sep='\t', encoding='utf-8')


    def executar(self):

        print("Processo de coleta de câmbio Bitcoin Iniciado!")

        self.limpar_diretorios()

        self.extrair_dados()

        self.salvar_json()

        self.transformar_dados()

        self.salvar_txt()

        print("Processo de coleta de câmbio Bitcoin finalizado!")

        return self.df
