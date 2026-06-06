# Whatsapp-Broadcast
Is a bot used to broadcast whatsapp messages. However, since this is FREE, there are limitations to how many you can send to at once.


#WARNING !! This could result the used whatsapp number to be blocked, this program has already accounted for that, but it could still be blocked since Whatsapp has strict policies

Current Setting : 
    Time interval between messages in each batch (5 people) : 1 minute
    Time interval between batches : 10 minut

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

libraries are in the requirement.txt
