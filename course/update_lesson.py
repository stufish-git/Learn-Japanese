"""Put a re-recorded lesson into the app page(s): length, scene times, audio version and transcript version.
   python3 update_lesson.py N audio_version page.html [page.html ...] [sw.js]
Run it for both pages (index.html on main, and the Claude version), then copy lessonN.mp3 and lessonN.tl.json into course/ of each.
With sw.js it also raises that lesson's transcript ?v= in CORE_FILES. Bump CORE in sw.js yourself, once per release."""
import sys,re,json,glob
n=int(sys.argv[1]);v=sys.argv[2];H='/home/claude/course/'
tl=glob.glob(f'{H}Lesson {n} - *.timeline.json')[0]
ch=[[re.sub(r' \d$','',a),b] for a,b in json.load(open(tl.replace('.timeline','')))]
dur=round(json.load(open(tl))['dur'],1)
for f in sys.argv[3:]:
    s=open(f).read()
    if f.endswith('sw.js'):
        m=re.search(rf'(course/lesson{n}\.tl\.json\?v=)(\d+)',s);s=s.replace(m[0],m[1]+str(int(m[2])+1))
    else:
        i=s.index('var AUC=[')+8;a,e=json.JSONDecoder().raw_decode(s[i:]);c=a[n-1];assert c['n']==n
        c.update(dur=dur,ch=ch,v=v,tl=c.get('tl',0)+1);s=s[:i]+json.dumps(a,ensure_ascii=False)+s[i+e:]
        json.dump(a,open('course.json','w'),ensure_ascii=False)
    open(f,'w').write(s);print(f,n,dur,v)
