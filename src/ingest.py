import os
import pandas as pd
import kagglehub

def download_dataset():
    print("Baixando dataset do Kaggle...")

    path = kagglehub.dataset_download("blastchar/telco-customer-churn")

    print(f"Dataset baixado em: {path}")
    return path


def ingest():
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/lake", exist_ok=True)

    dataset_path = download_dataset()

    # Encontrar o CSV dentro da pasta baixada
    files = os.listdir(dataset_path)
    csv_file = [f for f in files if f.endswith(".csv")][0]

    full_path = os.path.join(dataset_path, csv_file)

    print(f"Lendo arquivo: {full_path}")

    df = pd.read_csv(full_path)

    # Salvar cópia RAW (boa prática de Data Lake)
    raw_path = "data/raw/telco.csv"
    df.to_csv(raw_path, index=False)

    print(f"Arquivo RAW salvo em: {raw_path}")

    # Converter para Parquet (camada lake)
    lake_path = "data/lake/telco.parquet"
    df.to_parquet(lake_path, index=False)

    print(f"Arquivo Parquet salvo em: {lake_path}")
    print("Ingestão concluída!")


if __name__ == "__main__":
    ingest()