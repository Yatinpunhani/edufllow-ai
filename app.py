import os,json,time,html
import streamlit as st
from google import genai
from google.genai import types
from engine import database,rows,execute,normalize
from school import tick
from scene import scene
st.set_page_config(page_title='EduFlow | School Operations',layout='wide')
def secret(k,default=''):
 try:return st.secrets.get(k,os.getenv(k,default))
 except Exception:return os.getenv(k,default)
if 'db' not in st.session_state:
 st.session_state.db=database(); st.session_state.school={}; st.session_state.feed=[]; st.session_state.report=''; st.session_state.evidence=[]
d=st.session_state.db
st.markdown('<style>.block-container{max-width:1100px;padding-top:1.5rem}</style>',unsafe_allow_html=True)
st.title('EduFlow · Virtual School')
st.caption('One classroom · Three teachers · One Principal')
visual=st.empty()
with st.form('command'):
 policy=st.text_area('Government instruction',placeholder='Add French to your curriculum from class 6th to 8th only.'); run=st.form_submit_button('Execute policy',type='primary')
if run and policy.strip():
 st.session_state.evidence=[]; st.session_state.policy_subject=''; live=st.empty(); key=secret('GEMINI_API_KEY'); model=secret('GEMINI_MODEL','gemini-3.5-flash-lite')
 def emit(role,title,data):
  st.session_state.evidence.append((role,title,data)); live.info(f'{role} · {title}');
  with visual.container():
   e=dict(st.session_state.school.get('last',{})); e.update(role=role,text=str(data),title=title)
   import re
   match=re.search(r'Grade (\d+)',title)
   if match: e['grade']=match.group(1)
   if isinstance(data,dict) and 'subject' in data: st.session_state.policy_subject=data['subject']
   if st.session_state.get('policy_subject'): e['subject']=st.session_state.policy_subject
   if 'Classroom board' in title: e['syllabus']=str(data)
   st.markdown(scene(e,rows(d,'subjects')),unsafe_allow_html=True)
   st.write(f'{role} · {title}'); st.write(data)
 def ask(role,prompt):
  if not key: raise ValueError('Missing GEMINI_API_KEY')
  client=genai.Client(api_key=key)
  for attempt in range(4):
   try:
    r=client.models.generate_content(model=model,contents=f'You are the {role}. Return requested JSON only. '+prompt,config=types.GenerateContentConfig(response_mime_type='application/json')); return normalize(json.loads(r.text),prompt)
   except Exception as e:
    code=getattr(e,'code',None)
    if isinstance(e,(ValueError,TypeError)) and attempt<3:
     live.warning(f'{role}: correcting invalid structured response'); continue
    if attempt==3 or not (code in (429,500,502,503,504) or any(str(x) in str(e) for x in (429,500,502,503,504))): raise ValueError(f'Gemini {code or type(e).__name__}; model {model}. Check availability and quota.') from None
    live.warning(f'Gemini temporarily unavailable; retry {attempt+1}/3'); time.sleep(2**attempt)
 try: st.session_state.report=execute(d,policy,ask,emit)
 except Exception as e: st.session_state.report='Request failed; uncommitted changes reverted. '+str(e)[:250]
 live.empty()
if st.session_state.report: st.info('Principal → Government: '+st.session_state.report)
@st.fragment(run_every=4)
def campus():
 e=tick(d,st.session_state.school); st.session_state.school['last']=e
 st.markdown(scene(e,rows(d,'subjects')),unsafe_allow_html=True)
 st.write('**'+e['role']+' · '+e['title']+'**')
 st.write(e['text'])
 st.caption('Subjects: '+ ' · '.join(r['name'] for r in rows(d,'subjects')))
 feed=st.session_state.feed; feed.append(e); del feed[:-12]
 for item in reversed(feed[-3:]): st.caption(item['role']+' · '+item['text'])
visual.empty()
campus()
if st.session_state.evidence:
 with st.expander('Latest policy evidence'):
  for role,title,data in st.session_state.evidence: st.caption(role+' / '+title); st.write(data)
st.caption('Fictional school · Scheduled activity is scripted; policy execution uses Gemini · One room rotates grade cohorts · Session-local data')
