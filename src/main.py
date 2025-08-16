import psycopg2
import json
import logging
from elasticsearch import Elasticsearch

# Setup logging
logging.basicConfig(
    filename='migration.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    connection = None
    try:
        # PostgreSQL connection config
        pg_config = {
            'dbname': 'newdb',
            'user': 'postgres',
            'password': 'pass123',
            'host': 'localhost',
            'port': '5432'
        }

        # Connect to PostgreSQL
        logging.info("Connecting to PostgreSQL...")
        connection = psycopg2.connect(**pg_config)
        logging.info("Connected to PostgreSQL.")

        # Create cursor
        cursor = connection.cursor()

        # Execute SQL query
        cursor.execute("SELECT id, name, marks, qualified FROM exam where id = 16301;")
        rows = cursor.fetchall()
        print(f"Fetched {len(rows)} rows from exam table.")

        # Connect to Elasticsearch
        es = Elasticsearch(
            hosts=[{'host': 'localhost', 'port': 9200, 'scheme': 'http'}],
            http_auth=('elastic', 'pass123')
        )

        index_name = "exam_data"

        # Create index with mapping if it doesn't exist
        if not es.indices.exists(index=index_name):
            mapping = {
                "mappings": {
                    "properties": {
                        "id": {"type": "integer"},
                        "name": {"type": "text"},
                        "marks": {"type": "integer"},
                        "qualified": {"type": "boolean"}
                    }
                }
            }
            es.indices.create(index=index_name, body=mapping)
            print(f"Index '{index_name}' created.")
        else:
            print(f"Index '{index_name}' already exists.")

        # Index each row into Elasticsearch
        for row in rows:
            data = {
                'id': row[0],
                'name': row[1],
                'marks': row[2],
                'qualified': row[3]
            }

            json_data = json.dumps(data)
            print("Indexing JSON:", json_data)
            logging.info(f"Indexing row: {json_data}")

            # Index into Elasticsearch with row['id'] as document ID
            es.index(index=index_name, id=data['id'], body=data)

        cursor.close()
        logging.info("Cursor closed.")

    except Exception as e:
        print("Error:", e)
        logging.error(f"Error occurred: {e}")

    finally:
        if connection is not None:
            connection.close()
            logging.info("PostgreSQL connection closed.")

if __name__ == "__main__":
    main()
