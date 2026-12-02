from os import path
import uuid
import json
import datetime
from..log.log import log_error
from ..validation.auth_valid import Auth_valid
from ..filehandling.filehandl import *
from ..filehandling.path import *   

class Signup_Staf(Auth_valid):

    def __init__(self):
        ob=file_manage()
        self.dict = {}
        list=ob.open_file(path.path_staff)
        self.dict["id"] = uuid.uuid4().hex[:4]
        self.validation_email(self.dict)
        now = datetime.datetime.now()
        self.dict["date"] = str(now.strftime("%d/%m/%Y"))            
        list.append(self.dict)
        ob.write_file(path.path_staff,list)
                    
    def display(self):
        print("ID:", self.dict["id"])
        print("Name:", self.dict["name"])
        print("Email:", self.dict["email"])
        print("Password:", self.dict["password"])
        print("Mobile:", self.dict["mobile"])
        print("Signup Date & Time:", self.dict["date"]) 
        print("---------------------------SINGUP SUCCESFULL--------------------")                          
 