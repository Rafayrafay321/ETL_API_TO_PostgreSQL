
from api_request import Request
from auth import headers,URL

class BusinessSearch:
    def __init__(self,term,location,price=None):
        self._param = {'term' : term,'location' : location}
        if price is not None:
            self._param['price'] = price
        self._business_list = self.search_businesses()
        
    def search_businesses(self):
        business_search_request = Request.get_content(url=URL,param=self._param)
        return business_search_request['businesses'] if business_search_request is not None else []

    def parse_businesses(self,data):
         # Categories data : 'categories': [{'alias': 'bakeries', 'title': 'Bakeries'}]
        categories = ''.join([category['title'] for category in data['categories']])
        # Longitude and latitude data :  'coordinates': {'latitude': 45.5232, 'longitude': -73.583459}
        latitude = data['coordinates']['latitude']
        longitude = data['coordinates']['longitude']
        # Location example : 'location': { 'display_address': ['316 Avenue du Mont-Royal E', 'Montreal, QC H2T 1P7', 'Canada']}
        location = ','.join(data['location']['display_address'])

        return {"id" : data['id'], "name" : self._add_escape_sequence(data['name']), "image_url" : data['image_url'], "url" : data['url'],
                "review_count" : data['review_count'], "categories" : categories, "rating" : data['rating'],
                "latitude" : latitude, "longitude" : longitude, "price" : data.get('price','N/A'), "location" : location,
                "display_phone" : data['display_phone']
               }
    def _add_escape_sequence(self,data):
        return data.replace("'","''")
    
    def get_result(self):
        return[self.parse_businesses(business) for business in self._business_list]
    


        