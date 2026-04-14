#import time
#import os
from flask import Flask
from flask import redirect,url_for,render_template,jsonify
from flask import request
#from openai import OpenAI
import requests
#import ast
#from ailink import *
from scorekeep import *
#
apiSCOREKEEP=Flask(__name__)
#
#----------------------------------------------------------------------------#
#Function:  API_SCOREKEEP_AddScore()
#function
#username
#addscore
#----------------------------------------------------------------------------#
@apiSCOREKEEP.route("/scorekeep_add")
def API_SCOREKEEP_AddScore():
    dictGet=request.args
    strUsername=dictGet["username"]
    strAdd=dictGet["addscore"]
    if((strAdd.isnumeric)!=False):
        nAdd=int(strAdd)
        dictSCORE=SCOREKEEP_Open("scorekeep.txt")
        nTotal=SCOREKEEP_AddScore(dictSCORE,strUsername,nAdd)
        SCOREKEEP_Close(dictSCORE)
    dictScore=dict()
    dictScore["function"]="API_SCOREKEEP_AddScore()"
    dictScore["return"]=str(nTotal)
    jsonReturn=jsonify(dictScore)
    return jsonReturn
#
#----------------------------------------------------------------------------#
#Function:  API_SCOREKEEP_GetScore()
#----------------------------------------------------------------------------#
@apiSCOREKEEP.route("/scorekeep_get")
def API_SCOREKEEP_GetScore():
    dictGet=request.args
    strUsername=dictGet["username"]
    #
    dictSCORE=SCOREKEEP_Open("scorekeep.txt")
    nTotal=SCOREKEEP_GetScore(dictSCORE,strUsername)
    SCOREKEEP_Close(dictSCORE)
    strScore=str(nTotal)
    #
    dictReturn=dict()
    dictReturn["function"]="API_SCOREKEEP_GetScore()"
    dictReturn["return"]=strScore
    jsonReturn=jsonify(dictReturn)
    return jsonReturn
#
#----------------------------------------------------------------------------#
#
#----------------------------------------------------------------------------#
if(__name__=="__main__"):
    apiSCOREKEEP.run(debug="True",host="0.0.0.0",port=5051)
