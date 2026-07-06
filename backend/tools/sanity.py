import os
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path="../.env")

PROJECT_ID = os.getenv("SANITY_PROJECT_ID")
DATASET = os.getenv("SANITY_DATASET")
API_VERSION = os.getenv("SANITY_API_VERSION", "2024-01-01")


def fetch_available_watches():
    query = """
    *[_type == "product" && status == "available"]{
      _id,
      name,
      brand,
      price,
      movement,
      gender,
      status,
      description,
      "slug": slug.current,
      "imageUrl": images[0].asset->url
    }
    """

    url = f"https://{PROJECT_ID}.api.sanity.io/v{API_VERSION}/data/query/{DATASET}"

    response = requests.get(url, params={"query": query})
    response.raise_for_status()

    data = response.json()
    return data.get("result", [])