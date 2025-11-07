
import requests
from auth import headers
import json

class Request:
    def __init__(self):
        _header = headers
    
    @staticmethod
    def get_content(url,param):
        response = requests.get(url=url,headers=headers,params=param)
        if response.status_code == 200:
            return response.json()
        else:
            print(f'Request completed with error. Response Code:{response.status_code}')
            print(response.text)
            return None
