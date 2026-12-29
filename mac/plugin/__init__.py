import importlib.util,json,pathlib

_spec=importlib.util.spec_from_file_location(__name__+'_inheritance',pathlib.Path(__file__).with_name('inheritance.py'));_inheritance=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_inheritance);selection=_inheritance.Selection()
SCHEMA={'name':'opencode_work','description':'Use your Mac-local OpenCode for authorized coding below ~/HermesProjects. Inherit current Hermes model and effort unless explicitly overridden. Tools may require direct terminal approval. No GPT escalation from this worker. Mac review is not a host-enforced read-only mount.','parameters':{'type':'object','properties':{'project':{'type':'string'},'task':{'type':'string','maxLength':64000},'mode':{'type':'string','enum':['build','review']},'model':{'type':'string','enum':['muse-glimmer-1.5-30b','inkling-2-mini']},'reasoning_effort':{'type':'string','enum':['low','medium','high','xhigh']}},'required':['project','task'],'additionalProperties':False}}
def work(args,**kwargs):
    try:
        path=pathlib.Path.home()/'.local/share/ai4000-code/run_worker.py';spec=importlib.util.spec_from_file_location('mac_code',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        route,policy=selection.resolve(args,**kwargs)
        result=m.run(**(dict(args)|route));result['selection']=policy
        return json.dumps(result)
    except Exception as e:return json.dumps({'status':'blocked_or_failed','message':str(e)[:500],'automatic_retry':False})
def register(ctx):
    ctx.register_middleware('llm_request',selection.observe)
    ctx.register_tool(name='opencode_work',toolset='ai4000_opencode_worker',schema=SCHEMA,handler=work)
