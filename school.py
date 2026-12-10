def tick(d,state):
    roster=[dict(r) for r in d.execute('SELECT t.*,c.syllabus FROM timetable t JOIN curriculum c ON c.subject=t.subject AND c.grade=t.grade ORDER BY t.grade,t.period')]
    if not roster: return {'role':'Principal','title':'School idle','text':'No scheduled classes','subject':'—','grade':'—','teacher':'—','phase':0}
    phase=state.get('phase',0)
    if phase==0 or state.get('lesson') not in roster:
        state['lesson']=roster[state.get('cursor',0)%len(roster)]; state['cursor']=state.get('cursor',0)+1; phase=0
    l=state['lesson']; s=l['subject']; g=l['grade']
    teacher={'Mathematics':'Rahul Verma','Science':'Anita Sharma'}.get(s,'Neha Singh')
    roles=['Teacher','Student','Teacher','Student','Teacher','Principal']
    messages=[f'{teacher}: Today we are studying {l["syllabus"]}.','Could you explain the first concept with an example?',f'{teacher}: Let us work through a simple example together.','I will try the practice exercise now.',f'{teacher}: Lesson completed. Sending class report to Principal.','Class report received. Next period may begin.']
    state['phase']=(phase+1)%6
    return dict(role=roles[phase],title=f'Grade {g} · {s}',text=messages[phase],subject=s,grade=g,teacher=teacher,phase=phase,syllabus=l['syllabus'])
