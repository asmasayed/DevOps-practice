import os
import requests
from datetime import datetime

#Collect the url to check
url="https://www.arconnet.com"

#try to see if the url is responding
try:
    #get request is gonna take the url and return header with metadata
    response=requests.get(url,timeout=5)

    #if any issues then fallback here
    response.raise_for_status()

    #Python has a status code variable along with the response returned which we check here
    status="UP" if response.status_code==200 else "DOWN"
    print(status)

except Exception as err:
    print("Server error: ",err)
    status="DOWN"
    print(status)

#create a new log for this url
new_log=f"{datetime.now()} - {url} - {status}\n"
with open("logs.txt","a") as log:
    log.write(new_log)
print(new_log)
