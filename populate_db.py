from db import DB
import pandas as pd
import os

if __name__ == "__main__":
    db = DB(host="localhost", port=5432, database="postgres", user="postgres", password="postgres")
    
    pasta = "02 silver-validated"
    
    for file in os.listdir(pasta):
        if file.endswith('.parquet'):
            df = pd.read_parquet(os.path.join(pasta, file))
            nome_tabela = file.replace(".parquet", "")
            db.create_table(nome_tabela, df.columns.tolist())
            db.insert_data(nome_tabela, df)
    
    db.close()