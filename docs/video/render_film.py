from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,math
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'assets/film'; W,H=1280,720; FPS=15; DURATION=85
OUT.mkdir(parents=True,exist_ok=True)
Path('/tmp/meais-film').mkdir(parents=True,exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,b=False):return ImageFont.truetype(B if b else F,n)
scenes=[(0,'The work that keeps coming back.','Finding answers. Copying information. Chasing the next step.',['Information','Handoffs','Follow-up']), (13,'Another tool is another job.','Your team needs the work to get done.',['People','AI agents','Software']), (16,'An AI-native service house.','One team to design, build and operate a defined workflow.',['Understand','Build','Operate']), (30,'Start with one bottleneck.','Choose a task. Agree a baseline. Test a focused solution.',['Enquiry','Document','Answer']), (48,'Knowledge that connects to action.','Approved sources, connected tools and accountable people.',['Company Brain','Managed agents','AI operator']), (61,'Control belongs in the workflow.','Limit access. Require approval. Keep people accountable.',['Permissions','Human review','Action']), (69,'Measure what matters.','Less repetitive work. Lower avoidable cost. More time.',['Time','Cost','Quality']), (79,'Bring us the task that keeps coming back.','Let’s find out what better could look like.',['meais.co.uk','salah@meais.co.uk'])]
proc=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(FPS),'-i','-','-i',str(OUT/'narration.mp3'),'-c:v','libx264','-preset','fast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-t','85','-movflags','+faststart',str(OUT/'meais-explainer.mp4')],stdin=subprocess.PIPE,stderr=open('/tmp/meais-film/encode.log','w'))
for frame in range(DURATION*FPS):
 t=frame/FPS;s=max(i for i,x in enumerate(scenes) if t>=x[0]);start,title,sub,labels=scenes[s];progress=min(1,(t-start)/1.2)
 im=Image.new('RGB',(W,H),'#091e34');d=ImageDraw.Draw(im)
 for x in range(0,W,64):d.line((x,0,x,H),fill='#10283e')
 for y in range(0,H,64):d.line((0,y,W,y),fill='#10283e')
 d.text((70,42),'MEAIS',font=font(31,True),fill='white');d.text((910,52),'AI-NATIVE SERVICE HOUSE',font=font(15),fill='#57e6c6')
 words=title.split();lines=[];line=''
 for word in words:
  candidate=(line+' '+word).strip()
  if d.textlength(candidate,font=font(49,True))>1100:lines.append(line);line=word
  else:line=candidate
 lines.append(line)
 y=145+int((1-progress)*16)
 for line in lines:d.text((70,y),line,font=font(49,True),fill='white');y+=65
 d.text((70,y+26),sub,font=font(23),fill='#b9cbd9')
 n=len(labels);gap=28;boxw=(1140-(n-1)*gap)/n;by=425
 for j,label in enumerate(labels):
  x=70+j*(boxw+gap);active=int((t-start)/2)%n==j
  d.rounded_rectangle((x,by,x+boxw,by+115),radius=16,fill='#15354a',outline='#57e6c6' if active else '#315064',width=2)
  d.text((x+boxw/2,by+56),label,anchor='mm',font=font(23,True),fill='#57e6c6' if active else 'white')
  if j<n-1:
   cx=x+boxw;d.line((cx,by+57,cx+gap,by+57),fill='#57e6c6',width=2)
   dot=cx+((t*25)%gap);d.ellipse((dot-4,by+53,dot+4,by+61),fill='#57e6c6')
 d.text((70,625),'Designed around your work. Measured against your baseline.',font=font(17),fill='#b9cbd9')
 d.rectangle((70,678,1210,681),fill='#284459');d.rectangle((70,678,70+1140*t/DURATION,681),fill='#57e6c6')
 if frame==int(27*FPS):im.save(OUT/'poster.jpg',quality=93)
 proc.stdin.write(im.tobytes())
proc.stdin.close();assert proc.wait()==0
print(OUT/'meais-explainer.mp4')
