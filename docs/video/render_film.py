from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,math,json
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'assets/film';FPS=24;W,H=1280,720
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(OUT/'narration.mp3')]))+.3
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,b=False):return ImageFont.truetype(B if b else F,n)
navy='#091e34';teal='#28d8b4';blue='#3359ef';coral='#ff715b';amber='#ffc857'
scenes=[(0,'Your best people are busy.','Finding information. Copying it. Chasing the next step.',navy,'busy'),(9,'Time is a business cost.','Delays cost opportunities.',blue,'clock'),(13,'Another tool. Another job.','Your team needs the work to get done.','#f0f5ff','tools'),(16,'An AI-native service house.','People, AI agents and software. One accountable team.',navy,'house'),(30,'Start with one bottleneck.','An enquiry. A document. A missing answer.','#fff3ec','tasks'),(40,'Prove it against your baseline.','Map the work. Test the result. Measure the change.',blue,'method'),(48,'Knowledge that connects to action.','Company Brain. Managed agents. Fractional AI operator.',navy,'network'),(61,'Control belongs in the workflow.','Limited access. Human approval. Accountable people.','#e9fcf6','security'),(69,'Measure what matters.','Less repetitive work. Lower avoidable cost. More time.',navy,'value'),(79,'Bring us the task','that keeps coming back.',blue,'cta')]
def ease(x):return 1-(1-max(0,min(1,x)))**3
def txt(d,xy,text,size=26,fill='white',bold=False,anchor=None):d.text(xy,text,font=font(size,bold),fill=fill,anchor=anchor)
def card(d,x,y,w,h,color,label,ink=navy):
 d.rounded_rectangle((x+6,y+8,x+w+6,y+h+8),radius=20,fill='#00000020');d.rounded_rectangle((x,y,x+w,y+h),radius=20,fill=color);txt(d,(x+w/2,y+h/2),label,23,ink,True,'mm')
def draw(t):
 s=max(i for i,z in enumerate(scenes) if t>=z[0]);start,title,sub,bg,kind=scenes[s];local=t-start;p=ease(local/.7);dark=bg in [navy,blue];ink='white' if dark else navy
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 # Large geometry carries motion, rather than a static grid.
 d.ellipse((1010+int(math.sin(t*.3)*20),-180,1500,310),fill=teal if bg==blue else (blue if dark else '#dbe5ff'))
 txt(d,(65,35),'MEAIS',30,ink,True);txt(d,(66,83),'AI-NATIVE SERVICE HOUSE',14,teal if dark else blue)
 yy=145+int((1-p)*22)
 txt(d,(65,yy),title,46,ink,True);txt(d,(65,yy+67),sub,23,ink)
 if kind=='busy':
  for j,(label,c) in enumerate([('Find the file',amber),('Copy the details',teal),('Chase the reply',coral)]):
   x=110+j*345;y=340+math.sin(t*1.5+j)*14;card(d,x,y,285,160,c,label)
   for k in range(3):d.line((x+30,y+35+k*12,x+110,y+35+k*12),fill=navy,width=3)
 elif kind=='clock':
  cx,cy=350,450;d.ellipse((cx-110,cy-110,cx+110,cy+110),fill='white');d.ellipse((cx-95,cy-95,cx+95,cy+95),outline=navy,width=5)
  a=t*.4;d.line((cx,cy,cx+70*math.sin(a),cy-70*math.cos(a)),fill=blue,width=7);d.line((cx,cy,cx+40,cy+10),fill=navy,width=8)
  txt(d,(580,390),'Searching. Repeating.',36,'white',True);txt(d,(580,447),'Waiting. Rechecking.',36,'white',True)
 elif kind=='tools':
  for j,c in enumerate([coral,blue,teal,amber]):
   x=100+j*280;card(d,x,360+math.sin(t+j)*15,210,155,c,['Inbox','Spreadsheet','CRM','Documents'][j],navy if j!=1 else 'white')
  txt(d,(110,565),'Connect the work between the tools.',29,navy,True)
 elif kind=='house':
  d.polygon([(660,300),(1110,300),(885,250)],fill=teal)
  for j,label in enumerate(['PEOPLE','AGENTS','SOFTWARE']):
   x=660+j*155;d.rounded_rectangle((x,325,x+135,535),radius=16,fill=[blue,coral,teal][j]);txt(d,(x+67,430),label,17,navy if j else 'white',True,'mm')
  txt(d,(80,370),'Design.',46,'white',True);txt(d,(80,435),'Build.',46,teal,True);txt(d,(80,500),'Operate.',46,'white',True)
 elif kind=='tasks':
  for j,label in enumerate(['An enquiry waiting','A document to check','An answer to find']):
   y=320+j*90;d.rounded_rectangle((90,y,1190,y+70),radius=16,fill='white');d.ellipse((112,y+16,150,y+54),fill=[coral,blue,teal][j]);txt(d,(180,y+18),label,28,navy,True)
 elif kind=='method':
  for j,label in enumerate(['MAP THE TASK','TEST THE WORK','MEASURE THE RESULT']):
   x=75+j*405;d.ellipse((x,350,x+95,445),fill=[amber,teal,coral][j]);txt(d,(x+47,398),str(j+1),40,navy,True,'mm');txt(d,(x,480),label,21,'white',True)
   if j<2:
    for k in range(5):d.ellipse((x+135+k*44,393,x+143+k*44,401),fill='white')
 elif kind=='network':
  center=(640,440);nodes=[(210,360,'Approved knowledge',amber),(1050,360,'Connected tools',coral),(330,550,'Managed agents',blue),(960,550,'Human operator',teal)]
  for x,y,l,c in nodes:
   d.line((x,y,*center),fill=c,width=3);q=(t*.3)%1;dx=x+(640-x)*q;dy=y+(440-y)*q;d.ellipse((dx-6,dy-6,dx+6,dy+6),fill='white');card(d,x-140,y-37,280,75,c,l,'white' if c==blue else navy)
  d.ellipse((535,335,745,545),fill='white');txt(d,center,'Company\nBrain',28,navy,True,'mm')
 elif kind=='security':
  d.polygon([(280,310),(410,360),(390,470),(345,530),(280,565),(215,530),(170,470),(150,360)],fill=blue)
  d.line((215,425,265,475,355,375),fill='white',width=15)
  for j,label in enumerate(['Access only what is needed','Approve important actions','Keep a named owner']):
   yy=330+j*85;d.ellipse((575,yy+4,600,yy+29),fill=[blue,teal,coral][j]);txt(d,(625,yy),label,27,navy,True)
 elif kind=='value':
  for j,(label,caption,c) in enumerate([('TIME','Less repetitive work',teal),('COST','Less avoidable effort',amber),('QUALITY','Results people can check',coral)]):
   x=80+j*405;d.rounded_rectangle((x,330,x+350,550),radius=24,fill=c);txt(d,(x+25,365),label,35,navy,True);txt(d,(x+25,450),caption,21,navy)
  txt(d,(80,590),'Measure the result before expanding.',20,'white')
 elif kind=='cta':
  txt(d,(75,365),'Let’s find out what better could look like.',35,'white',True);d.rounded_rectangle((75,450,940,555),radius=22,fill=teal);txt(d,(110,478),'salah@meais.co.uk',39,navy,True);txt(d,(80,590),'meais.co.uk',27,'white')
 d.rectangle((65,677,1215,681),fill=ink);d.rectangle((65,677,65+1150*min(1,t/D),681),fill=teal if dark else blue)
 # Restrained fade from previous composition in the first half-second.
 if local<.4 and s>0:
  overlay=Image.new('RGB',(W,H),scenes[s-1][3]);im=Image.blend(overlay,im,ease(local/.4))
 return im
if __name__=='__main__':
 OUT.mkdir(exist_ok=True);Path('/tmp/meais-film').mkdir(exist_ok=True)
 review=ROOT/'docs/video/keyframes';review.mkdir(exist_ok=True)
 for t in [3,11,14.5,25,35,43,53,64,73,81]:draw(t).save(review/f'review-{t:g}.jpg',quality=88)
 draw(25).save(OUT/'poster.jpg',quality=94)
 proc=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(FPS),'-i','-','-i',str(OUT/'narration.mp3'),'-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-t',str(D),'-movflags','+faststart',str(OUT/'meais-explainer.mp4')],stdin=subprocess.PIPE,stderr=open('/tmp/meais-film/encode.log','w'))
 for frame in range(math.ceil(D*FPS)):proc.stdin.write(draw(frame/FPS).tobytes())
 proc.stdin.close();assert proc.wait()==0
 print('Rendered',D,'seconds',FPS,'fps')
