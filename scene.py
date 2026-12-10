from html import escape

def scene(event,subjects):
    role=event.get('role','Principal'); phase=event.get('phase',0); teacher=event.get('teacher','Neha Singh')
    def person(x,y,name,active=False,shirt='#597d91'):
        dot = '<circle cy="-37" r="4" fill="#24956c"/>' if active else ''
        return f'<g transform="translate({x},{y})"><ellipse cy="42" rx="20" ry="5" fill="#c8c5bb"/><path d="M-8 24 L-9 40 M8 24 L9 40" stroke="#354450" stroke-width="7" stroke-linecap="round"/><rect x="-15" y="-3" width="30" height="30" rx="9" fill="{shirt}"/><circle cy="-15" r="12" fill="#c99370"/><path d="M-12 -17 Q-10 -35 8 -27 L12 -17" fill="#39434b"/>{dot}<text y="57" text-anchor="middle" font-size="11" fill="#334155">{escape(name)}</text></g>'
    students=''
    for i in range(8):
        x=365+(i%4)*100;y=260+(i//4)*105
        students+=person(x,y,'',role=='Student' and i==2,'#7894ae')+f'<rect x="{x-33}" y="{y+5}" width="66" height="24" rx="4" fill="#b99773"/><rect x="{x-12}" y="{y+8}" width="24" height="12" rx="2" fill="#f9f6ed"/>'
    staff=''.join(person(95+i*90,340,n.split()[0],False) for i,n in enumerate(['Rahul Verma','Anita Sharma','Neha Singh']) if n!=teacher)
    # Only one classroom; grade labels denote the cohort currently occupying it.
    return f'''<svg viewBox="0 0 850 450" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;background:#f8f5ee;border-radius:14px;font-family:Arial,sans-serif"><rect x="15" y="15" width="270" height="220" rx="12" fill="#e6e8df" stroke="#a8b1a5"/><rect x="15" y="250" width="270" height="185" rx="12" fill="#e9e4da" stroke="#b9b1a2"/><rect x="300" y="15" width="535" height="420" rx="12" fill="#eee9df" stroke="#b9b1a2"/><g font-size="14" font-weight="bold" fill="#344654"><text x="30" y="42">PRINCIPAL'S OFFICE</text><text x="30" y="277">STAFF ROOM</text><text x="320" y="42">CLASSROOM · GRADE {escape(str(event.get('grade','—')))}</text></g><rect x="70" y="125" width="150" height="45" rx="6" fill="#a88969"/>{person(145,110,'Principal',role=='Principal','#405c63')}{staff}<rect x="340" y="60" width="455" height="80" rx="6" fill="#23483f"/><text x="567" y="94" text-anchor="middle" font-size="23" fill="#fff">{escape(str(event.get('subject','School')))[:45]}</text><text x="567" y="119" text-anchor="middle" font-size="12" fill="#d6e9d9">{escape(str(event.get('syllabus',''))[:65])}</text>{person(565,180,teacher,role=='Teacher')}{students}<text x="30" y="415" font-size="11" fill="#52636b">Three faculty members · rotating periods</text></svg>'''
