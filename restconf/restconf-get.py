import json
import os

import requests
import urllib3

urllib3.disable_warnings()

url = 'https://192.168.10.21/restconf/data/ietf-interfaces:interfaces'
headers = {
    'Accept': 'application/yang-data+json',
    'Content-Type': 'application/yang-data+json',
}
response = requests.get(url, auth=('rest', os.environ['RC_PASS']), headers=headers, verify=False)
print(response)
print(json.dumps(response.json(), indent=2))
