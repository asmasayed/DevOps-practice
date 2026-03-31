import os
from datetime import datetime
import requests
from flask import Flask, jsonify, request, Response
import json

app=Flask(__name__)

with open("logs.json","r") as f:
    logs=json.load(f)

@app.route("/favicon.ico")
def clearIssue():
    return Response(status=204)

@app.route("/check",methods=["POST"])
def checkWebsite():
    
    url=request.json.get("url")
    #try to see if the url is responding
    try:
        #get request is gonna take the url and return header with metadata
        response=requests.get(url,timeout=5)

        #if any issues then fallback here
        response.raise_for_status()

        #Python has a status code variable along with the response returned which we check here
        status="UP" if response.status_code==200 else "DOWN"

    except Exception as err:
        print("Server error: ",err)
        status="DOWN"

    #create a new log for this url
    new_log={
        "url":url,
        "status":status,
        "date":str(datetime.now())
    }
    logs.append(new_log)
    with open("logs.json", "w") as l:
        json.dump(logs, l, indent=4)
    return jsonify(logs)

@app.route("/logs",methods=['GET'])
def getLogs():
    return jsonify(logs)

@app.route("/logs",methods=['DELETE'])
def deleteLog():
    logs.clear()
    with open("logs.json","w") as l:
        json.dump([],l)
    return {"message":"All Logs deleted"}


if __name__=="__main__":
    app.run(debug=True)