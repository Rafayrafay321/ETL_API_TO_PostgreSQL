import psycopg
import configparser
from pathlib import Path
from queries import create_business_table,create_business_schema

config = configparser.ConfigParser()
config_path = Path(__file__).parents[0]/ 'config.ini'
config.read(config_path)
db_config = config['database']

class DatabaseDriver:
    def __init__(self):
        self._conn = psycopg.connect(
            host=db_config['host'],
            dbname=db_config['dbname'],
            user=db_config['user'],
            password=db_config['password'],
            port=db_config['port']
        )
        self._cur = self._conn.cursor()
    
    def execute_query(self,query):
        self._cur.execute(query)
    
    def setup(self):
        self.execute_query(create_business_schema)
        self.execute_query(create_business_table)