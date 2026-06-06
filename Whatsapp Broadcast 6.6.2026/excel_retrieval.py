import pandas as pd
import os
import openpyxl
from pathlib import Path

dev_mode = False    

def tlp_format (telephone : str):
    if telephone.startswith('0'):
        telephone = '62'+telephone[1:]
        return telephone
    elif telephone.startswith('+'):
        telephone = telephone[1:]
        return telephone
    #GOLDEN CASE
    elif telephone.startswith('62'):
        return telephone
    else:
        telephone = '62'+telephone
        return telephone

def file_名字():
    print("The file MUST be in the same folder path as this python file")
    while True :
        file_name = input("Enter file name : ")
        if file_name.endswith(".xlsx"):
            return file_name
        else :
            file_name = file_name +".xlsx"
            return file_name

def get_contacts():
    file_name = file_名字()
    file_path = Path(__file__).parent/ file_name
    if(dev_mode):
        print(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found in the same folder as the python file : {file_name}")
    
    if(dev_mode):
        print(f"File found : {file_path}")
    df = pd.read_excel(file_path, engine="openpyxl", dtype={"Name" : str, "Telephone" : str})

    contacts = []

    #The title of the column must be exactly "Name" and "Telephone" respectively
    for _, row in df.iterrows():
        name = row["Name"]
        telephone = row["Telephone"]
        telephone = tlp_format(telephone)
        contacts.append({"name" : name, 
                         "telephone" : telephone})  

    if(dev_mode):
        print(contacts)
    return contacts 

    

#========================================================For testing============================================================
'''
def tlp_format (telephone : str):
    if telephone.startswith('0'):
        telephone = '62'+telephone[1:]
        print("Case 1 : ", telephone)
        return telephone
    elif telephone.startswith('+'):
        telephone = telephone[1:]
        print("Case 2 : ", telephone)
        return telephone
    #GOLDEN CASE
    elif telephone.startswith('62'):
        print("Case 3 : ", telephone)
        return telephone
    else:
        telephone = '62'+telephone
        print("Case 4 : ", telephone)
        return telephone
    
tlp_format('0895381890028')
tlp_format('+62895381890028')
tlp_format('62895381890028')
tlp_format('895381890028')
'''



