from pathlib import Path
import configparser

config = configparser.ConfigParser()
config_path = Path(__file__).parents[0]/ 'config.ini'
config.read(config_path)

API_KEY = config['api']['key']
URL = config['api']['url']
headers = {'Authorization': f'Bearer {API_KEY}'}




