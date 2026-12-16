"""Run only from trusted code. Treat the media branch as untrusted data."""
import datetime as dt, json, os, re, subprocess, sys, time
from pathlib import Path
from zoneinfo import ZoneInfo
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

CHANNELS = {'Guessland':('UC7NKteUWl3sphnDSPVqRrOQ',15),
            'HistoryRoyale':('UCfRJx77kI1mvJRnh0jC4v7A',21),
            'MapLies':('UCfSbtT-9WJ0BnmKmgZiRBRg',21)}
ZONE = ZoneInfo('Europe/Vienna')
API = 'https://www.googleapis.com/youtube/v3/'

def require(ok, message):
    if not ok: raise ValueError(message)

def request(url, token='', data=None, headers=None, method=None):
    h = dict(headers or {})
    if token: h['Authorization']='Bearer '+token
    return urlopen(Request(url,data,headers=h,method=method),timeout=120)

def refresh(secret):
    payload = urlencode(dict(secret,grant_type='refresh_token')).encode()
    return json.load(request('https://oauth2.googleapis.com/token',data=payload))['access_token']

def get(token, resource, **params):
    return json.load(request(API+resource+'?'+urlencode(params),token))

def identify(token, channel):
    rows=get(token,'channels',mine='true',part='contentDetails')['items']
    require(len(rows)==1 and rows[0]['id']==CHANNELS[channel][0],'Wrong YouTube account')
    return rows[0]['contentDetails']['relatedPlaylists']['uploads']

def slot(day, channel):
    return dt.datetime.combine(day,dt.time(CHANNELS[channel][1]),ZONE).astimezone(dt.timezone.utc)

def metadata(row,when):
    title,desc,tags=[row[x] for x in ('title','description','tags')]
    require(0<len(title)<=100 and title.lower().endswith('#shorts') and
            len(desc.encode())<=5000 and not re.search('[<>]',title+desc) and
            isinstance(tags,list) and len(','.join(tags))<=450,'Invalid metadata')
    return {'snippet':{'title':title,'description':desc,'tags':tags,'categoryId':'22','defaultLanguage':'en'},
            'status':{'privacyStatus':'private','selfDeclaredMadeForKids':False,
                      'publishAt':when.isoformat().replace('+00:00','Z')}}

def check_media(path):
    require(path.is_file() and not path.is_symlink() and path.stat().st_size<100000000,'Invalid media')
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
    video,=[v for v in info['streams'] if v['codec_type']=='video']
    audio,=[v for v in info['streams'] if v['codec_type']=='audio']
    duration=float(info['format']['duration'])
    require((video['width'],video['height'])==(1080,1920) and video['avg_frame_rate'] in ('30/1','60/1')
            and 15<=duration<=35 and abs(float(audio['duration'])-duration)<0.4,'Format or duration')
    result=subprocess.run(['ffmpeg','-nostdin','-xerror','-i',str(path),'-af','ebur128=peak=true',
                           '-f','null','-'],capture_output=True,check=True,text=True)
    report=result.stderr.split('Summary:')[-1]
    loud=float(re.search(r'I:\s+([-\d.]+) LUFS',report)[1])
    peak=float(re.search(r'Peak:\s+([-\d.]+) dBFS',report)[1])
    require(-15<=loud<=-13 and peak<=-0.5,'Loudness or clipping')
    print(path.name,duration,loud,peak)

def free(token, playlist, meta):
    ids=[v['contentDetails']['videoId'] for v in get(token,'playlistItems',playlistId=playlist,
        part='contentDetails',maxResults=50)['items']]
    if not ids: return True
    videos=get(token,'videos',part='snippet,status',id=','.join(ids))['items']
    require(len(videos)==len(ids),'Incomplete channel listing')
    return not any(v['snippet']['title'].strip().casefold()==meta['snippet']['title'].strip().casefold()
        or v['status'].get('publishAt')==meta['status']['publishAt'] for v in videos)

def reserve(channel,day):
    # Atomic Git ref is durable even if the runner dies during the upload.
    name=f'refs/tags/yt-slot/{day}/{channel}'
    subprocess.run(['gh','api','--silent','-X','POST','repos/'+os.environ['GITHUB_REPOSITORY']+'/git/refs',
                    '-f','ref='+name,'-f','sha='+os.environ['GITHUB_SHA']],check=True)

def upload(token,path,meta):
    r=request('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers=false',
              token,json.dumps(meta).encode(),{'Content-Type':'application/json','X-Upload-Content-Type':'video/mp4',
              'X-Upload-Content-Length':str(path.stat().st_size)})
    url=r.headers['Location']
    require(urlsplit(url).scheme=='https' and urlsplit(url).hostname in ('www.googleapis.com','youtube.googleapis.com'),'Unexpected upload host')
    return json.load(request(url,token,path.read_bytes(),{'Content-Type':'video/mp4'},'PUT'))['id']

def run(channel,day,folder,mode):
    path=folder/(channel+'.mp4')
    row=json.loads((folder/'plan.json').read_text())[channel]
    when=slot(day,channel)
    meta=metadata(row,when)
    check_media(path)
    print(channel,meta['status']['publishAt'])
    if mode=='dry': return
    require(mode in ('check','live'),'Invalid mode')
    token=refresh(json.loads(os.environ['YT_'+channel.upper()]))
    playlist=identify(token,channel)
    if not free(token,playlist,meta):
        print('Existing title or scheduled slot. Skipped.');return
    if mode=='check':return
    require(row.get('status')=='ready' and row.get('voice_checked') is True,'Missing editorial or voice check')
    require(when>dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=15),'Missed publishing window')
    reserve(channel,day)
    vid=upload(token,path,meta)
    print('Uploaded https://youtu.be/'+vid,flush=True)
    for _ in range(12):
        rows=get(token,'videos',id=vid,part='status,snippet')['items']
        if rows:
            status=rows[0]['status']
            require(rows[0]['snippet']['channelId']==CHANNELS[channel][0] and
                    status.get('uploadStatus') not in ('failed','rejected','deleted'),'Check upload in Studio')
            if status.get('uploadStatus')=='processed' and status.get('privacyStatus')=='private' and status.get('publishAt')==meta['status']['publishAt']:
                print('Schedule verified',status['publishAt']);return
        time.sleep(10)
    raise RuntimeError('Unverified schedule. Check Studio before retrying')

if __name__=='__main__':
    day=dt.date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else dt.datetime.now(ZONE).date()
    folder=Path('media/episodes')/str(day)
    require(not any(p.is_symlink() for p in [folder,*folder.parents,folder/'plan.json']),'Symlink')
    failed=False
    for channel in CHANNELS:
        try: run(channel,day,folder,os.getenv('MODE','dry'))
        except Exception as e:
            failed=True
            print(channel,type(e).__name__,str(e) if isinstance(e,(ValueError,RuntimeError)) else getattr(e,'code','Check workflow logs'))
    sys.exit(int(failed))
