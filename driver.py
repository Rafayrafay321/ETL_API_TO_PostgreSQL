import configparser
from pathlib import Path
from database.databasedriver import DatabaseDriver
from api.businesssearch import BusinessSearch
import argparse
from database.queries import *

config = configparser.ConfigParser()
config_path = Path(__file__).parents[0]/"config.ini"
config.read(config_path)

parser = argparse.ArgumentParser(
    description="A Example yelp business finder based on parameters such as term, location, price"
)

API_KEY = config['api']['key']
headers = {'authorization': f'Bearer {API_KEY}'}

def to_string(data):
    return [str(value) for value in data.values()]

def main():
    args = parser.parse_args()
    b = BusinessSearch(term=args.term,location=args.location,price=args.price)
    db = DatabaseDriver()
    db.setup()

    queries = [insert_business_table.format(*to_string(result)) for result in b.get_result()]
    query_to_execute = "BEGIN; \n" + '\n'.join(queries) +"\n COMMIT;"
    db.execute_query(query_to_execute)

if __name__ == "__main__":
    parser._action_groups.pop()
    required = parser.add_argument_group('reguired arguments')
    optional = parser.add_argument_group('optional argumnets')

    required.add_argument('-t','--term',metavar='',required=True,
                            help="Search term, for example \"food\" or \"restaurants\". The term may also be business names, such as \"Starbucks.\".")
    required.add_argument('-l','--location',metavar='',required=True,
                            help="This string indicates the geographic area to be used when searching for businesses.")
    optional.add_argument('-p','--price',metavar='',required=False,type=int,default=1,
                            help="Pricing levels to filter the search result with: 1 = $, 2 = $$, 3 = $$$, 4 = $$$$.")

    main()