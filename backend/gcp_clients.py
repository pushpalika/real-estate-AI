from functools import lru_cache
import os
from typing import Optional

from google.cloud import firestore, bigquery


@lru_cache()
def get_firestore_client() -> Optional[firestore.Client]:
    project_id = os.getenv("GCP_PROJECT_ID")
    if not project_id:
        # Allow running locally without GCP configuration
        return None
    return firestore.Client(project=project_id)


@lru_cache()
def get_bigquery_client() -> Optional[bigquery.Client]:
    project_id = os.getenv("GCP_PROJECT_ID")
    if not project_id:
        return None
    return bigquery.Client(project=project_id)
