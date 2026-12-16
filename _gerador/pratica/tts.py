import json, urllib.request, hashlib, os, sys, base64
KEY=os.environ.get('ELEVEN_KEY','')
D=os.path.expanduser('~/work/audio')
def tts(text):
    t=text if text.rstrip()[-1:] in '.?!' else text+'.'
    fn=os.path.join(D, hashlib.md5(t.encode()).hexdigest()+'.mp3')
    if not os.path.exists(fn):
        body=json.dumps({"text":t,"model_id":"eleven_flash_v2_5","language_code":"en",
          "voice_settings":{"stability":1.0,"similarity_boost":1.0,"style":0.0,"use_speaker_boost":False,"speed":0.85}}).encode()
        req=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/XrExE9yKIg1WjnnlVkGX?output_format=mp3_44100_64',data=body,
          headers={'xi-api-key':KEY,'Content-Type':'application/json'})
        with urllib.request.urlopen(req, timeout=60) as r: open(fn,'wb').write(r.read())
    return fn
def datauri(text):
    return 'data:audio/mpeg;base64,'+base64.b64encode(open(tts(text),'rb').read()).decode()
if __name__=='__main__':
    print(tts(sys.argv[1]), os.path.getsize(tts(sys.argv[1])))
