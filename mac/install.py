"""Member-owned Apple Silicon Mac setup. No sudo or embedded credentials."""
import argparse, copy, datetime, fcntl, getpass, hashlib, json, os, pathlib, platform, shlex, shutil, subprocess, sys, tempfile, urllib.error, urllib.parse, urllib.request, zipfile
HERE=pathlib.Path(__file__).resolve().parent
ROOT=pathlib.Path.home()/'.local/share/ai4000-code'
PROJECTS=pathlib.Path.home()/'HermesProjects'
ALLOWED=('muse-glimmer-1.5-30b','inkling-2-mini')
SHA='bb743972e90a818371c432e7076646b7fb2872b94c8b3ebd31717de4c636253d'
RELEASE='https://github.com/anomalyco/opencode/releases/download/v2.6.6/opencode-darwin-arm64.zip'
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None

def endpoint(value):
 u=urllib.parse.urlsplit(value.strip())
 if u.scheme!='https' or not u.hostname or not u.hostname.endswith('.ts.net') or u.username or u.password or u.query or u.fragment or u.path.rstrip('/')!='/v1':
  raise ValueError('Use the full private Tailscale HTTPS model address ending /v1 supplied by the owner')
 if u.port in (None,443):raise ValueError('Use your assigned model-service port; the owner dashboard on 443 is not a model endpoint')
 return urllib.parse.urlunsplit((u.scheme,u.netloc,'/v1','',''))

def discover(url,key):
 request=urllib.request.Request(url+'/models',headers={'Authorization':'Bearer '+key,'Accept':'application/json'})
 opener=urllib.request.build_opener(NoRedirect())
 with opener.open(request,timeout=15) as response:
  data=json.loads(response.read(1024*1024))
 rows={x['id']:x for x in data.get('data',[]) if x.get('id') in ALLOWED}
 if not rows:raise ValueError('No current allowed model was discovered; ask the owner to check your endpoint')
 for model,row in rows.items():
  n=row.get('context_length')
  if not isinstance(n,int) or not 8192<=n<=1048576:raise ValueError('Model context metadata is missing; ask the owner to correct it')
 return rows

def configure(template,url,key_path,rows):
 c=copy.deepcopy(template);provider=c['providers']['local'];provider['settings'].update(baseURL=url,apiKey='{file:'+str(key_path)+'}')
 provider['models']={k:v for k,v in provider['models'].items() if k in rows}
 preferred='muse-glimmer-1.5-30b' if 'muse-glimmer-1.5-30b' in rows else 'inkling-2-mini'
 c['model']='local/'+preferred
 for model,row in rows.items():
  provider['models'][model]['limit']['context']=row['context_length']
  provider['models'][model]['capabilities']['input']=['text']
 c['skills']=[str(ROOT/'skills')];c['instructions']=[str(ROOT/'WORKER.md')]
 for agent in c.get('agents',{}).values():
  if isinstance(agent,dict):
   chosen=str(agent.get('model','')).split('/',1)[-1].split('#',1)[0]
   if chosen not in rows:agent['model']='local/'+preferred+'#high'
   agent['permissions']=[{'action':'subagent','resource':'*','effect':'deny'}]
 c['permissions']=[{'action':'*','resource':'*','effect':'ask'},{'action':'read','resource':'*','effect':'allow'},{'action':'subagent','resource':'*','effect':'deny'}]
 return c

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--endpoint');parser.add_argument('--check-only',action='store_true')
 parser.add_argument('--enable-hermes-worker',action='store_true');parser.add_argument('--hermes-home',type=pathlib.Path)
 a=parser.parse_args()
 if platform.system()!='Darwin' or platform.machine()!='arm64':raise SystemExit('This kit supports Apple Silicon Macs only')
 os.umask(0o077)
 old={}
 if (ROOT/'config/opencode.json').exists():old=json.loads((ROOT/'config/opencode.json').read_text())
 previous=old.get('providers',{}).get('local',{}).get('settings',{}).get('baseURL','')
 entered=a.endpoint or input('Your assigned model endpoint'+(' ['+previous+']' if previous else '')+': ').strip() or previous
 url=endpoint(entered);key_path=ROOT/'api-key'
 key=key_path.read_text().strip() if key_path.exists() else getpass.getpass('Your dedicated model API key (hidden): ').strip()
 if not key or not key.isascii() or any(c.isspace() for c in key):raise ValueError('Paste only the key, without quotes, spaces or Bearer')
 rows=discover(url,key)
 print('Authenticated model discovery succeeded: '+', '.join(k+' ('+str(v['context_length'])+' tokens)' for k,v in rows.items()))
 print('This checks discovery, not an actual chat or coding task.')
 if a.check_only:return
 cli=shutil.which('hermes') if a.enable_hermes_worker else None
 home=a.hermes_home.expanduser().resolve() if a.hermes_home else None
 if a.enable_hermes_worker and (not cli or not home or not (home/'config.yaml').is_file()):
  raise ValueError('Optional Hermes handoff requires a matching hermes CLI and explicit --hermes-home containing its config.yaml. Direct OpenCode can be installed without this flag.')
 helper=pathlib.Path.home()/'.local/bin/ai-code'
 if helper.exists() and 'ai4000-code' not in helper.read_text():raise ValueError('Existing ai-code command belongs to another installation; refusing to replace it')
 for folder in (ROOT,ROOT/'runtime',ROOT/'config',ROOT/'state',ROOT/'cache',PROJECTS):folder.mkdir(parents=True,exist_ok=True)
 with (ROOT/'worker.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:raise ValueError('OpenCode is active; finish or close its session before updating')
  binary=ROOT/'runtime/opencode';receipt=ROOT/'runtime/opencode.sha256'
  if binary.exists() and (not receipt.exists() or receipt.read_text().strip()!=hashlib.sha256(binary.read_bytes()).hexdigest()):
   raise ValueError('Existing binary does not match its saved installation receipt; inspect before replacing')
  if not binary.exists():
   with tempfile.TemporaryDirectory() as temp:
    archive=pathlib.Path(temp)/'opencode.zip'
    subprocess.run(['curl','--fail','--location','--proto','=https','--proto-redir','=https','--max-time','300','--output',str(archive),RELEASE],check=True)
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=SHA:raise ValueError('Release checksum mismatch; no executable installed')
    with zipfile.ZipFile(archive) as z:
     entries=[x for x in z.infolist() if pathlib.PurePosixPath(x.filename).name=='opencode' and not x.is_dir()]
     if len(entries)!=1:raise ValueError('Unexpected release archive')
     binary.write_bytes(z.read(entries[0]));binary.chmod(0o700);receipt.write_text(hashlib.sha256(binary.read_bytes()).hexdigest()+'\n')
  stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
  backup=ROOT/'backups'/stamp;backup.mkdir(parents=True,mode=0o700)
  for p in (ROOT/'config/opencode.json',ROOT/'run_worker.py',helper):
   if p.exists():shutil.copy2(p,backup/p.name)
  if not key_path.exists():key_path.write_text(key)
  key_path.chmod(0o600)
  config=configure(json.loads((HERE/'opencode.template.json').read_text()),url,key_path,rows)
  (ROOT/'config/opencode.json').write_text(json.dumps(config,indent=2)+'\n')
  shutil.copytree(HERE/'skills',ROOT/'skills',dirs_exist_ok=True);shutil.copy2(HERE/'WORKER.md',ROOT/'WORKER.md');shutil.copy2(HERE/'run_worker.py',ROOT/'run_worker.py')
  helper.parent.mkdir(parents=True,exist_ok=True)
  helper.write_text('#!/bin/sh\n# ai4000-code\nexec '+shlex.quote(sys.executable)+' '+shlex.quote(str(ROOT/'run_worker.py'))+' --interactive "$@"\n');helper.chmod(0o700)
  if a.enable_hermes_worker:
   plugin=home/'plugins/ai4000-opencode-worker'
   if plugin.exists():shutil.copytree(plugin,backup/'hermes-worker-plugin')
   plugin.mkdir(parents=True,exist_ok=True)
   for name in ('__init__.py','inheritance.py','plugin.yaml'):shutil.copy2(HERE/'plugin'/name,plugin/name)
   env=os.environ.copy();env['HERMES_HOME']=str(home)
   subprocess.run([cli,'plugins','doctor','ai4000-opencode-worker'],env=env,check=True)
   subprocess.run([cli,'plugins','enable','ai4000-opencode-worker'],env=env,check=True)
 print('OpenCode is configured locally. Run:')
 print('mkdir -p ~/HermesProjects/first-check')
 print('~/.local/bin/ai-code ~/HermesProjects/first-check')
 print('Mac tools use your account and approval prompts; review is not filesystem-enforced read-only. Inference context goes to the workstation.')
 if a.enable_hermes_worker:print('Restart the matching idle Hermes agent, then verify an explicit OpenCode handoff in a named test project.')
 else:print('Hermes settings were not changed. Configure its endpoint in the app; optional worker handoff is a separate step in the guide.')

if __name__=='__main__':
 try:main()
 except urllib.error.HTTPError as e:raise SystemExit('Endpoint returned HTTP '+str(e.code)+'. Check the assigned address, Tailscale and your dedicated key; response text withheld.')
 except (ValueError,OSError,subprocess.CalledProcessError) as e:raise SystemExit(str(e))
