import requests
from Utilities.readproperties import baseurl


class BaseAPI:
    baseurl = baseurl()

    def get(self, endpoint=None, params=None, headers=None):
        return requests.get(f"{self.baseurl}{endpoint}", params=params, headers=headers)

    def post(self, endpoint=None, data=None, json=None, headers=None):
        return requests.post(f"{self.baseurl}{endpoint}", data=data, json=json, headers=headers)

    def put(self, endpoint=None, data=None, json=None, headers=None):
        return requests.put(f"{self.baseurl}{endpoint}", data=data, json=json, headers=headers)

    def patch(self, endpoint=None, data=None, json=None, headers=None):
        return requests.patch(f"{self.baseurl}{endpoint}", data=data, json=json, headers=headers)

    def delete(self, endpoint=None, data=None, headers=None):
        return requests.delete(f"{self.baseurl}{endpoint}", data=data, headers=headers)
