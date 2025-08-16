# Migration from PostgreSQL to Elasticsearch

This project provides tools and scripts to migrate data from a PostgreSQL database into Elasticsearch.

## Structure
- `src/` - Source code for migration logic
- `config/` - Configuration files (database, Elasticsearch, logging)
- `logs/` - Log files
- `tests/` - Unit and integration tests

## Quick Start
1. Install dependencies: `pip install -r requirements.txt`
2. Configure your database and Elasticsearch settings in `config/`
3. Run the migration: `python src/main.py`

## Requirements
- Python 3.8+
- PostgreSQL
- Elasticsearch
#Test
## Usage
Edit the configuration files in `config/` to match your environment, then run the migration script.

## License
MIT
