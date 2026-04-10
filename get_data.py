import requests
import pandas as pd

def get_data(cep):
    endpoint = f"https://viacep.com.br/ws/{cep}/json/"
    response = requests.get(endpoint)

    if response.status_code == 200:
        cep_info = response.json()
        if cep_info and "erro" not in cep_info:
            return cep_info

    return None

users_path = r"01 bronze-raw\users.csv"
users_df = pd.read_csv(users_path)

cep_lists = users_df["cep"].tolist()


cep_info_list = []

for cep in cep_lists:
    cep_info = get_data(cep.replace("-", ""))
    if cep_info:
        print(cep_info)
        cep_info_list.append(cep_info)

cep_info_df = pd.DataFrame(cep_info_list)
cep_info_df.to_csv(r"01 bronze-raw\cep_info.csv", index=False)