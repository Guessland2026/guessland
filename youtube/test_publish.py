import unittest,datetime as dt
from unittest.mock import patch,Mock
from pathlib import Path
import publish as p
class Test(unittest.TestCase):
 def test_clock(self):
    for month,hour in [(1,14),(7,13)]:
        for c in p.CHANNELS:
            self.assertEqual(p.slot(dt.date(2027,month,17),c).hour,hour+(0 if c=='Guessland' else 6))
 def test_channel(self):
    with patch.object(p,'get',return_value={'items':[{'id':'other'}]}),self.assertRaises(ValueError):
        p.identify('token','Guessland')
 def test_duplicates(self):
    for title,date in [('title','later'),('other','today')]:
        with patch.object(p,'get',side_effect=[{'items':[{'contentDetails':{'videoId':'a'}}]},
           {'items':[{'snippet':{'title':title},'status':{'publishAt':date}}]}]):
            self.assertFalse(p.free('token','list',{'snippet':{'title':'Title'},'status':{'publishAt':'today'}}))
 def test_bad_title(self):
    with self.assertRaises(ValueError):p.metadata(dict(title='invalid',description='',tags=[]),None)
 def test_schedule(self):
    m=p.metadata(dict(title='Test #shorts',description='ok',tags=[]),p.slot(dt.date(2027,1,1),'MapLies'))
    self.assertEqual(m['status'],dict(privacyStatus='private',publishAt='2027-01-01T20:00:00Z',selfDeclaredMadeForKids=False))
 def test_redirect(self):
    with patch.object(p,'request',return_value=Mock(headers={'Location':'https://example.org'})),self.assertRaises(ValueError):
        p.upload('token',Path(__file__),{})
 def test_lock(self):
    with patch.object(p.subprocess,'run',side_effect=RuntimeError),patch.dict(p.os.environ,GITHUB_REPOSITORY='a/b',GITHUB_SHA='abc'),self.assertRaises(RuntimeError):
        p.reserve('MapLies','2026-12-17')
 def test_missing_audio(self):
    info={'streams':[{'codec_type':'video'}]}
    with patch.object(Path,'is_file',return_value=True),patch.object(p.subprocess,'check_output',return_value=p.json.dumps(info)),self.assertRaises(ValueError):
        p.check_media(Path(__file__))
 def test_silence(self):
    info={'streams':[dict(codec_type='audio',duration=20),dict(codec_type='video',height=1920,width=1080,avg_frame_rate='30/1')],'format':dict(duration=20)}
    with patch.object(p.subprocess,'check_output',return_value=p.json.dumps(info)),patch.object(p.subprocess,'run',return_value=Mock(stderr='Summary: I: -70.0 LUFS Peak: -90.0 dBFS')),self.assertRaises(ValueError):
        p.check_media(Path(__file__))
