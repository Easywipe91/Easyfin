import subprocess as S,re,time,os
os.makedirs('bilder',exist_ok=True); n=[0]
def adb(*a,**k): return S.run(['adb',*a],capture_output=True,timeout=90,**k).stdout
def sh(c): return adb('shell',c).decode(errors='replace')
def shot(name):
    n[0]+=1; p=f'bilder/{n[0]:02d}_{name}.png'; open(p,'wb').write(adb('exec-out','screencap -p')); print('Bild',p,flush=True)
def dump():
    for _ in range(3):
        sh('uiautomator dump /sdcard/u.xml'); x=sh('cat /sdcard/u.xml')
        if '<node' in x: return x
        time.sleep(2)
    return ''
def find(pat):
    for m in re.finditer(r'<node[^>]*>',dump()):
        if re.search(pat,m.group(0)):
            b=list(map(int,re.findall(r'\d+',re.search(r'bounds="([^"]*)"',m.group(0)).group(1)))); return (b[0]+b[2])//2,(b[1]+b[3])//2
def tap(pat,wait=3,tries=8):
    for _ in range(tries):
        p=find(pat)
        if p: sh(f'input tap {p[0]} {p[1]}'); time.sleep(wait); print('ok',pat,flush=True); return True
        time.sleep(2)
    print('NICHT GEFUNDEN',pat,flush=True); shot('fehlt'); return False
def key(k,c=1,w=.7):
    for _ in range(c): sh(f'input keyevent {k}'); time.sleep(w)
P='net.privatebot.easyfin'; I=lambda i:f':id/{i}"'
print(adb('install','-r','Easyfin.apk').decode()); adb('logcat','-c')
sh(f'monkey -p {P} -c android.intent.category.LEANBACK_LAUNCHER 1'); time.sleep(4); shot('start'); time.sleep(6); shot('server')
tap(I('enter_server_address')); tap(I('address'),1); sh('input text https://demo.jellyfin.org/stable'); key(4,1,2); shot('adresse'); tap(I('confirm'),12); shot('benutzer')
if find(I('add_user_button')): tap(I('add_user_button'),5)
if find(I('use_credentials')): tap(I('use_credentials'),3)
tap(I('username'),1); sh('input text demo'); key(4,1,2); shot('login'); tap(I('confirm'),18); shot('home')
key(20,1,1.5); time.sleep(2); shot('home_zeile2'); key(20,1,1.5); key(22,2); time.sleep(3); shot('home_zeile3'); key(20,1,1.5); time.sleep(3); shot('home_zeile4')
key(19,5); time.sleep(1); key(20,1,1); key(19,1,1); time.sleep(1); shot('home_oben'); key(23,1,9); shot('bibliothek'); key(22,2); time.sleep(2); shot('bibliothek_reihe1'); key(20,1); time.sleep(2); shot('bibliothek_reihe2'); key(19,1); key(23,1,9); shot('detail'); key(20,1,1.5); time.sleep(2); shot('detail2'); key(20,1,1.5); time.sleep(3); shot('detail3'); key(20,1,1.5); time.sleep(3); shot('detail4')
key(4,2,3); shot('zurueck'); key(22,1); key(23,1,9); shot('bibliothek_b'); key(22,1); key(23,1,9); shot('detail_b'); key(20,1,1.5); time.sleep(3); shot('detail_b2'); key(19,3); key(23,1,20); shot('player'); key(23,1,2); shot('player_bedienung')
sh('am start -a android.intent.action.MAIN -c android.intent.category.HOME'); time.sleep(6); shot('launcher')
open('bilder/speicher.txt','w').write(sh(f'dumpsys meminfo {P}')[:3000]+sh(f'dumpsys gfxinfo {P}')[:1500])
l=adb('logcat','-d').decode(errors='replace'); open('bilder/log.txt','w').write(l[-400000:])
print('ABSTURZ' if 'FATAL EXCEPTION' in l else 'kein Absturz'); i=l.find('FATAL EXCEPTION'); print(l[i:i+3000] if i>=0 else '')
