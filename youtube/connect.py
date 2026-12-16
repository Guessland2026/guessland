"""Run locally on the owner's Mac. Never print tokens."""
import json,sys,subprocess
from google_auth_oauthlib.flow import InstalledAppFlow
from publish import CHANNELS,identify

repo='Guessland2026/guessland'
scopes=['https://www.googleapis.com/auth/youtube.upload','https://www.googleapis.com/auth/youtube.readonly']
for channel in CHANNELS:
    input('Enter für die Anmeldung bei '+channel+' ... ')
    flow=InstalledAppFlow.from_client_secrets_file(sys.argv[1],scopes,autogenerate_code_verifier=True)
    cred=flow.run_local_server(host='127.0.0.1',port=0,access_type='offline',prompt='consent select_account',authorization_prompt_message='',timeout_seconds=300)
    identify(cred.token,channel)
    if not cred.refresh_token: sys.exit('Kein Refresh-Token')
    data=json.dumps(dict(client_id=cred.client_id,client_secret=cred.client_secret,refresh_token=cred.refresh_token))
    subprocess.run(['gh','secret','set','YT_'+channel.upper(),'--env','youtube','--repo',repo],input=data,text=True,check=True)
    print(channel,'verifiziert')
