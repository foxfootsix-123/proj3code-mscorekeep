import time
import os
from flask import Flask
from flask import redirect,url_for,render_template,jsonify
from flask import request
from openai import OpenAI
import requests
import ast
from ailink import *
#from globalkeep import *
#
#apiAILINK=Flask(__name__)
app=Flask(__name__)
#
#--------------------------------------------------------------------------#
#Function:  API_AILINK_GetInfo()
#"function"
#"jsonString"
#--------------------------------------------------------------------------#
@app.route("/ailink_info",methods=["GET"])
def API_AILINK_GetInfo():
    dictGet=request.args
    strIn=dictGet["jsonString"]
    dictJSON=eval(strIn)
#
    dictAILINK=dict()
    strKey="sk-proj-FDPUCyeCspXAT1"
    strKey=strKey+"Tp7ut0SgE1k2CFi9VuGNxV6ulZrqL2rKyen2LEZYl-"
    strKey=strKey+"AUJCEOxhrR16eP3vQzT3BlbkFJspuz6dTjvOYdnXczlQm"
    strKey=strKey+"hdP"
    strKey=strKey+"st4HNt4OmK0L06F-ibOUo_y4_HQ5XIE7iwfL061ijBSCQg"
    strKey=strKey+"mIp94A"
    dictAILINK["gptapi"]=strKey
    strWord = AILINK_GetWord(dictAILINK)
    dictAILINK["strAIWord"]=dictAILINK["strGuessWord"]
    dictAILINK["strAICategory"]=dictAILINK["strGuessCategory"]
    dictAILINK["strAILength"]=str(dictAILINK["nGuessLength"])
    strHint=AILINK_GetHint(dictAILINK,strWord)
    dictAILINK["strAIHint"]=strHint
    jsonReturn=jsonify(dictAILINK)
    return jsonReturn
#
#--------------------------------------------------------------------------#
#Function:  API_AILINK_Call()
#"function"
#"jsonString"
#"strAILINKSession"
#--------------------------------------------------------------------------#
@app.route("/ailink_call",methods=["GET"])
def API_AILINK_Call():
    dictGet=request.args
    strJSON=dictGet["jsonString"]
    print(f"jsonstr {strJSON}")
#    dictAILINK=ast.literal_eval(strJSON)
    dictCall=eval(strJSON)
    dictCall["strAILINKSession"]=dictGet["strAILINKSession"]
    dictAILINK=dict()
#    
    # if(dictCall["strAILINKSession"]==""):
    #     strSession=GLOBALKEEP_GetNewSessionID(dictAILINK,"ailink.txt")
    # else:
    #     strSession=dictCall["strAILINKSession"]
#    strSession=dictCall["strAILINKSession"]
    dictAILINK["strSessionID"]=dictCall["strAILINKSession"]
    dictAILINK["strFileSave"]=dictCall["strAILINKSession"]
#    GLOBALKEEP_SessionWrite(dictAILINK,strSession)
#    GLOBALKEEP_SessionRead(dictAILINK,dictCall["strAILINKSession"])
    #
    if(dictGet["function"]=="AILINK_Open"):
        dictAILINK=AILINK_Open(dictAILINK)
    elif(dictGet["function"]=="AILINK_GetWord"):
        dictAILINK["gptapi"]=dictGet["gptapi"]        
        dictAILINK["strAIWord"]=AILINK_GetWord(dictAILINK)
        dictAILINK["strAICategory"]=dictAILINK["strGuessCategory"]
        dictAILINK["strAILength"]=str(dictAILINK["nGuessLength"])
    elif(dictGet["function"]=="AILINK_GetHint"):
        dictAILINK["gptapi"]=dictGet["gptapi"]
        dictAILINK["strAIHint"]=AILINK_GetHint(dictAILINK,dictAILINK["strAIWord"])
#        dictAILINK["strAICategory"]=dictAILINK["strGuessCategory"]
#        dictAILINK["strAILength"]=str(dictAILINK["nGuessLength"])
    elif(dictGet["function"]=="AILINK_Close"):
        AILINK_Close(dictAILINK)
#
#    GLOBALKEEP_SessionWrite(dictAILINK,dictCall["strAILINKSession"])
    #
    jsonReturn=jsonify(dictAILINK)
#    jsonReturn=str(dictAILINK)
    return jsonReturn
#
#--------------------------------------------------------------------------#
#Function:  API_AILINK_main()
#--------------------------------------------------------------------------#
@app.route("/ailink_main")
def API_AILINK_main():
    paramIn=dict()
    paramIn["key1"]="value1"
    paramIn["key2"]="value2"
#    responseOut=requests.get(url="http://127.0.0.1:5000/ailink_test",params=paramIn)
#    responseOut.json()
#    return responseOut
#    paramIn.json()
    return paramIn

#API_AILINK_main()
if(__name__=="__main__"):
    app.run(debug=True,host="0.0.0.0",port=5050)
