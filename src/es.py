from elasticsearch import Elasticsearch
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '../config/elasticsearch.env'))

def get_es_client():
    es = Elasticsearch(
        hosts=[{'host': os.getenv('localhost'), 'port': int(os.getenv('9200'))}],
        http_auth=(os.getenv('elastic'), os.getenv('pass123'))
    )
    return es
