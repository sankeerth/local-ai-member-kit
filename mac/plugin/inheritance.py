"""Session-scoped model/effort inheritance. Retains no prompts, keys or chat history."""
import collections,threading,time
MODELS=('muse-glimmer-1.5-30b','inkling-2-mini')
class Selection:
 def __init__(self):self.rows=collections.OrderedDict();self.lock=threading.Lock()
 def observe(self,request=None,session_id='',task_id='',model='',**kwargs):
  if not session_id or not task_id:return
  body=request or {};extra=body.get('extra_body') or {};reason=body.get('reasoning') or extra.get('reasoning') or {}
  effort=body.get('reasoning_effort') or extra.get('reasoning_effort') or (reason.get('effort') if isinstance(reason,dict) else None)
  template=extra.get('chat_template_kwargs') or body.get('chat_template_kwargs') or {}
  if isinstance(reason,dict) and reason.get('enabled') is False or template.get('enable_thinking') is False:effort='none'
  effort=effort or 'high' # Both deployed Basalt services default to High if no control is sent.
  row={'model':body.get('model') or model,'reasoning_effort':effort,'at':time.monotonic()}
  with self.lock:
   self.rows[(str(session_id),str(task_id))]=row;self.rows.move_to_end((str(session_id),str(task_id)))
   while len(self.rows)>128:self.rows.popitem(last=False)
 def resolve(self,args,session_id='',task_id='',**kwargs):
  with self.lock:row=dict(self.rows.get((str(session_id),str(task_id)),{}))
  if row and time.monotonic()-row['at']>7200:row={}
  out={};sources={}
  for field in ('model','reasoning_effort'):
   value=args.get(field)
   if value is None or value=='inherit':value=row.get(field);sources[field]='hermes-session'
   else:sources[field]='explicit-override'
   if value is None:raise ValueError('Active Hermes selection unavailable; make a new chat turn or explicitly select both worker model and effort. No role default was substituted.')
   out[field]=value
  model=str(out['model']).split('#',1)[0]
  if model not in MODELS:
   matches=[m for m in MODELS if model.endswith('/'+m) or model.endswith(':'+m)]
   if len(matches)!=1:raise ValueError('Selected model is not an allowed local worker model; GPT/cloud inheritance is blocked')
   model=matches[0]
  effort={'max':'xhigh','off':'none','minimal':'low'}.get(str(out['reasoning_effort']).lower(),str(out['reasoning_effort']).lower())
  if effort not in ('none','low','medium','high','xhigh'):raise ValueError('Selected effort is unsupported')
  requested=effort
  if model=='qwen4-35b-a3b' and effort=='medium':effort='high'
  if model=='muse-glimmer-1.5-30b' and effort=='none':effort='low'
  return {'model':model,'reasoning_effort':effort},{'sources':sources,'selected_model':model,'selected_effort':requested,'effective_effort':effort}
