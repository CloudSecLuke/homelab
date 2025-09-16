import os
import hashlib
import sys
from datetime import datetime

date_time = datetime.now()
path = "/"

current_working_directory = os.getcwd()
print("")
print("")
print("Your current working directory is: " + current_working_directory)
print("")
print("")
evidence_directory = os.mkdir(f"/tmp/evidence_{date_time}")
print("")
print("")
list_all_directories = os.listdir(path) > ~/evidence_directory/directory_listing.txt
def hash_a_file():

    #input =  ("Do you want to hash a file? ")
    #if input == 'Y' or input == 'Yes':
        #file_to_hash = input("Name of file to hash: ")
        sha256 = hashlib.sha256()
        with open("test.txt", 'rb') as f:
            while true:
                #hardcoded the buffer size
                data = f.read(65536)
                
                if not data:
                    break
                
                sha256.update(data)
        return sha256.hexdigest()
