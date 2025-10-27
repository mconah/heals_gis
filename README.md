# Appwrite Setup and Data Upload

This document provides instructions on how to set up the Appwrite collection and upload data to it.

## Prerequisites

- Python 3.6+
- An Appwrite project
- A CSV file with the outbreaks data

## Setup

1.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Create a `.env` file:**

    Create a `.env` file in the root of the project and add your Appwrite credentials:

    ```
    APPWRITE_ENDPOINT=https://cloud.appwrite.io/v1
    APPWRITE_PROJECT_ID=YOUR_PROJECT_ID
    APPWRITE_API_KEY=YOUR_API_KEY
    ```

## Scripts

### `setup_appwrite.py`

This script creates the Appwrite collection with the correct schema.

**Usage:**

```bash
python setup_appwrite.py
```

### `upload_csv_to_appwrite.py`

This script uploads data from a CSV file to the Appwrite collection.

**Usage:**

```bash
python upload_csv_to_appwrite.py path/to/your/csv_file.csv
```
