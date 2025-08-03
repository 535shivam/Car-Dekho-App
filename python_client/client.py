import requests

endpoints = "http://127.0.0.1:8000/car/list"   # isko yrl bhi hte h lekin isko hi sue krte h

getResponse = requests.get(endpoints)   # isme hm endpoint k data ko le rhe h
#print(getResponse.json())   # isse hmara data dict k form k rup m milega
print(getResponse.status_code)  # jase hmare pass error hone 404 aata h usi trh success hone pr 200 aayega