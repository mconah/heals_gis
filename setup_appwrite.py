import os
from appwrite.client import Client
from appwrite.services.databases import Databases
from appwrite.id import ID
from dotenv import load_dotenv

load_dotenv()

# Appwrite credentials
APPWRITE_ENDPOINT = os.getenv("APPWRITE_ENDPOINT")
APPWRITE_PROJECT_ID = os.getenv("APPWRITE_PROJECT_ID")
APPWRITE_API_KEY = os.getenv("APPWRITE_API_KEY")
DATABASE_ID = "outbreaks-db"
COLLECTION_ID = "outbreaks"


def setup_appwrite():
    """
    Sets up the Appwrite collection for the outbreaks data.
    """
    client = Client()
    (client
     .set_endpoint(APPWRITE_ENDPOINT)
     .set_project(APPWRITE_PROJECT_ID)
     .set_key(APPWRITE_API_KEY)
     )

    databases = Databases(client)

    try:
        # Create database
        databases.create(DATABASE_ID, "Outbreaks DB")
        print(f"Database '{DATABASE_ID}' created successfully.")
    except Exception as e:
        if "already exists" in str(e):
            print(f"Database '{DATABASE_ID}' already exists.")
        else:
            print(f"Error creating database: {e}")
            return

    try:
        # Create collection
        databases.create_collection(DATABASE_ID, COLLECTION_ID, "Outbreaks")
        print(f"Collection '{COLLECTION_ID}' created successfully.")
    except Exception as e:
        if "already exists" in str(e):
            print(f"Collection '{COLLECTION_ID}' already exists.")
        else:
            print(f"Error creating collection: {e}")
            return

    # Define attributes
    attributes = [
        {"name": "id_outbreak", "type": "string", "size": 255, "required": True},
        {"name": "Year", "type": "integer", "required": True},
        {"name": "icd10n", "type": "string", "size": 255, "required": False},
        {"name": "icd103n", "type": "string", "size": 255, "required": False},
        {"name": "icd104n", "type": "string", "size": 255, "required": False},
        {"name": "icd10c", "type": "string", "size": 255, "required": False},
        {"name": "icd103c", "type": "string", "size": 255, "required": False},
        {"name": "icd104c", "type": "string", "size": 255, "required": False},
        {"name": "Disease", "type": "string", "size": 255, "required": True},
        {"name": "Definition", "type": "string", "size": 1024, "required": False},
        {"name": "Country", "type": "string", "size": 255, "required": True},
        {"name": "iso2", "type": "string", "size": 2, "required": False},
        {"name": "iso3", "type": "string", "size": 3, "required": True},
        {"name": "unsd_region", "type": "string", "size": 255, "required": False},
        {"name": "unsd_subregion", "type": "string", "size": 255, "required": False},
        {"name": "who_region", "type": "string", "size": 255, "required": False},
        {"name": "DONs", "type": "string", "size": 255, "required": False},
    ]

    for attr in attributes:
        try:
            if attr["type"] == "string":
                databases.create_string_attribute(DATABASE_ID, COLLECTION_ID, attr["name"], attr["size"], attr["required"])
            elif attr["type"] == "integer":
                databases.create_integer_attribute(DATABASE_ID, COLLECTION_ID, attr["name"], attr["required"])
            print(f"Attribute '{attr['name']}' created successfully.")
        except Exception as e:
            if "already exists" in str(e):
                print(f"Attribute '{attr['name']}' already exists.")
            else:
                print(f"Error creating attribute '{attr['name']}': {e}")


    # Define indexes
    indexes = [
        {"name": "idx_year", "attributes": ["Year"]},
        {"name": "idx_country", "attributes": ["Country"]},
        {"name": "idx_disease", "attributes": ["Disease"]},
    ]

    for idx in indexes:
        try:
            databases.create_index(DATABASE_ID, COLLECTION_ID, idx["name"], "key", idx["attributes"])
            print(f"Index '{idx['name']}' created successfully.")
        except Exception as e:
            if "already exists" in str(e):
                print(f"Index '{idx['name']}' already exists.")
            else:
                print(f"Error creating index '{idx['name']}': {e}")


if __name__ == "__main__":
    setup_appwrite()
