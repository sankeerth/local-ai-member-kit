"""Mac-local OpenCode, dedicated state and local-desktop inference only. Not a Linux sandbox."""
import argparse,fcntl,json,os,pathlib,subprocess,tempfile
ROOT=pathlib.Path.home()/'.local/share/ai4000-code';PROJECTS=pathlib.Path.home()/'HermesProjects'
def run(project,task='',mode='build',model=None,reasoning_effort='high',interactive=False):
    project=pathlib.Path(project).expanduser().resolve()
    if not project.is_dir() or not project.is_relative_to(PROJECTS.resolve()) or project==PROJECTS.resolve():raise ValueError('Use an existing project below ~/HermesProjects')
    if mode not in ('build','review'):raise ValueError('Mode must be build or review')
    model=model or ('inkling-2-mini' if mode=='review' else 'muse-glimmer-1.5-30b')
    if model not in ('inkling-2-mini','muse-glimmer-1.5-30b') or reasoning_effort not in ('none','low','medium','high','xhigh'):raise ValueError('Unsupported local model/effort')
    effort='high' if model=='qwen4-35b-a3b' and reasoning_effort=='medium' else reasoning_effort
    env=os.environ.copy();env.update(OPENCODE_CONFIG=str(ROOT/'config/opencode.json'),OPENCODE_CONFIG_DIR=str(ROOT/'config'),XDG_CONFIG_HOME=str(ROOT/'config'),XDG_DATA_HOME=str(ROOT/'state'),XDG_STATE_HOME=str(ROOT/'state'),XDG_CACHE_HOME=str(ROOT/'cache'),OPENCODE_DISABLE_FREE_MODELS='1')
    config=json.loads((ROOT/'config/opencode.json').read_text());config['model']='local/'+model;config['default_agent']=mode;config['agents'][mode]['model']='local/'+model+'#'+effort
    with (ROOT/'worker.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return {'status':'busy','message':'Attach to your current local terminal instead'}
        session_config=ROOT/'config/active.json';session_config.write_text(json.dumps(config));env['OPENCODE_CONFIG']=str(session_config)
        command=[str(ROOT/'runtime/opencode'),'--standalone']
        if interactive:
            result=subprocess.run(command+['--continue'],cwd=project,env=env);return {'status':'completed' if result.returncode==0 else 'failed'}
        if not 0<len(task)<=64000:raise ValueError('Use a bounded task of up to64000characters')
        with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',prefix='ai4000-task-',suffix='.txt',dir=ROOT) as brief:
            brief.write(task);brief.flush()
            result=subprocess.run(command+['run','--format','json','--agent',mode,'--model','local/'+model+'#'+effort,'--file',brief.name,'Complete the attached bounded task.'],cwd=project,env=env,capture_output=True,text=True,timeout=600)
        # No --auto: approval-required tool actions must not be silently authorized by Hermes.
        return {'status':'completed' if result.returncode==0 else 'approval_or_error','model':model,'reasoning_effort':effort,'output':result.stdout[-12000:],'error':result.stderr[-1000:],'note':'Mac approval prompts may require direct ai-code; review is not a host-enforced read-only filesystem.'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('project');p.add_argument('--interactive',action='store_true');p.add_argument('--model');p.add_argument('--reasoning',default='high');a=p.parse_args();print(json.dumps(run(a.project,model=a.model,reasoning_effort=a.reasoning,interactive=a.interactive)))
