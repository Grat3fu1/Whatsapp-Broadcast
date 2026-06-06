#WARNING !! This could result the used whatsapp number to be blocked, this program has already accounted for that, but it could still be blocked since Whatsapp has strict policies

'''
Current Setting : 
    Time interval between messages in each batch (5 people) : 1 minute
    Time interval between batches : 10 minut
'''

'''
NEED DOCKER TO RUN (use cmd)
Docker run commands : 
type nul > .env
mkdir session
docker run -it --env-file "%cd%\.env" -v "%cd%\sessions:/app/.sessions" --rm -p 3000:3000 --name waha devlikeapro/waha

then open this link (Username and Password from cmd): 
http://localhost:3000/dashboard 

Follow from step 3-5
https://waha.devlike.pro/docs/overview/quick-start/ 
DO NOT USE THEIR COMMAND TO RUN THE DOCKER!!!
'''

import requests
from excel_retrieval import get_contacts, dev_mode
import time

url = "http://localhost:3000/api/sendText"

#Put in your api key, get it from docker
your_api_key = ""

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "X-Api-Key": your_api_key
}

def broadcast():
    contacts = get_contacts()
    responses = []
    universal_counter = 0
    counter = 0

    for contact in contacts:
        name = contact["name"]
        telephone = contact["telephone"]
        chat_id = telephone+"@c.us"
        data = {"chatId" : chat_id, 
                "text" : f"Hello {name}, how are you today ? This is an automated message, don't mind it",  
                "session" : "default"}
        
        response = requests.post(url, json=data, headers=headers)
        responses.append(response)

        status_code = response.status_code
        if(status_code == 201):
            print(f"Status Code : {status_code} --> Successfully sent ✅")
            print(f"Message to : {name} || {telephone} --> Succesfully sent ✅")
        else:
            print(f"Status Code : {status_code} --> Error")
        
        if(dev_mode):
            print(f"Text : {response.text}")
        
        response.raise_for_status

        universal_counter +=1 
        counter += 1
        print("Counter           :", counter)
        print("Universal Counter :", universal_counter)
        if counter == 5:
            print("Waiting 10 minute for next batch")
            counter = 0
            time.sleep(600)#10 minute in between batches of messages (5 messages)
        
        print("=============================== Waiting 1 minute =====================================")
        time.sleep(60)#1 minute in between single messages

    if(dev_mode):
        print(responses)

    return responses

broadcast()