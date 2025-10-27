import os
import pandas as pd
from appwrite.client import Client
from appwrite.services.databases import Databases
from appwrite.id import ID
from dotenv import load_dotenv
import argparse

load_dotenv()

# Appwrite credentials
APPWRITE_ENDPOINT = os.getenv("APPWRITE_ENDPOINT")
APPWRITE_PROJECT_ID = os.getenv("APPWRITE_PROJECT_ID")
APPWRITE_API_KEY = os.getenv("APPWRITE_API_KEY")
DATABASE_ID = "outbreaks-db"
COLLECTION_ID = "outbreaks"


def upload_csv_to_appwrite(csv_path: str):
    """
    Uploads data from a CSV file to the Appwrite collection.
    """
    client = Client()
    (client
     .set_endpoint(APPWRITE_ENDPOINT)
     .set_project(APPWRITE_PROJECT_ID)
     .set_key(APPWRITE_API_KEY)
     )

    databases = Databases(client)
    df = pd.read_csv(csv_path)

    for index, row in df.iterrows():
        try:
            data = {
                "id_outbreak": row["id_outbreak"],
                "Year": int(row["Year"]),
                "icd10n": row["icd10n"],
                "icd103n": row["icd103n"],
                "icd104n": row["icd104n"],
                "icd10c": row["icd10c"],
                "icd103c": row["icd103c"],
                "icd104c": row["icd104c"],
                "Disease": row["Disease"],
                "Definition": row["Definition"],
                "Country": row["Country"],
                "iso2": row["iso2"],
                "iso3": row["iso3"],
                "unsd_region": row["unsd_region"],
                "unsd_subregion": row["unsd_subregion"],
                "who_region": row["who_region"],
                "DONs": row["DONs"],
            }
            databases.create_document(DATABASE_ID, COLLECTION_ID, ID.unique(), data)
            print(f"Document for {row['id_outbreak']} created successfully.")
        except Exception as e:
            print(f"Error creating document for {row['id_outbreak']}: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Upload CSV data to Appwrite.")
    parser.add_argument("csv_path", type=str, help="The path to the CSV file.")
    args = parser.parse_args()
    upload_csv_to_appwrite(args.csv_path)
