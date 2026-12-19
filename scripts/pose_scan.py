import os,json,subprocess,glob
import cv2,numpy as np
import mediapipe as mp
start=int(os.environ["START"]);count=int(os.environ["COUNT"])
ids=[l.split("|")[1] for l in open("/tmp/list.txt") if l.startswith("shorts|")][start:start+count]
pose=mp.solutions.pose.Pose(static_image_mode=True,model_complexity=1,min_detection_confidence=0.4)
fm=mp.solutions.face_mesh.FaceMesh(static_image_mode=True,max_num_faces=1,refine_landmarks=False,min_detection_confidence=0.4)
rows=[];thumbs=[]
os.makedirs("/tmp/v",exist_ok=True)
for n,i in enumerate(ids):
    for f in glob.glob("/tmp/v/*"): os.remove(f)
    subprocess.run(["yt-dlp","-q","--no-progress","--cookies","/tmp/c.txt","--js-runtimes","node","--remote-components","ejs:github","-f","bv*[height<=480]+ba/b[height<=480]/b","--merge-output-format","mp4","-o","/tmp/v/%(id)s.%(ext)s",f"https://www.youtube.com/watch?v={i}"],capture_output=True,text=True)
    fs=glob.glob("/tmp/v/*")
    if not fs: print("dl fail",i,flush=True);continue
    cap=cv2.VideoCapture(fs[0]);fps=cap.get(5) or 30;k=0;hits=0;npz=0
    while True:
        ok,fr=cap.read()
        if not ok:break
        if k%4==0:
            rgb=cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)
            res=pose.process(rgb)
            if res.pose_landmarks: npz+=1
            if res.pose_landmarks:
                L=res.pose_landmarks.landmark
                if min(L[j].visibility for j in (0,11,12))>0.5:
                    sw=abs(L[11].x-L[12].x);nx,ny=L[0].x,L[0].y
                    sy=(L[11].y+L[12].y)/2
                    def near(w): return L[w].visibility>0.3 and L[w].y<sy-0.3*(sy-ny) and abs(L[w].y-ny)<1.0*sw and abs(L[w].x-nx)<1.6*sw
                    a,b=near(15),near(16)
                    if a or b:
                        mo=0.0
                        fr2=fm.process(rgb)
                        if fr2.multi_face_landmarks:
                            P=fr2.multi_face_landmarks[0].landmark
                            mo=abs(P[13].y-P[14].y)/max(1e-6,abs(P[10].y-P[152].y))
                        both=int(a and b)
                        print(f"HIT {i} {k/fps:.2f} both={both} mouth={mo:.2f}",flush=True)
                        rows.append({"id":i,"t":round(k/fps,2),"both":both,"mouth":round(mo,3)})
                        hits+=1
                        if len(thumbs)<100 and both and mo>0.05:
                            t=cv2.resize(fr,(180,int(fr.shape[0]*180/fr.shape[1])))
                            cv2.putText(t,f"{i[:6]} {k/fps:.1f} m{mo:.2f}",(2,12),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,255,255),1)
                            thumbs.append(t)
        k+=1
    print(n,i,"hits",hits,"frames",k,"poses",npz,flush=True)
json.dump(rows,open(f"/tmp/pose_{start}.json","w"))
if thumbs:
    H=max(t.shape[0] for t in thumbs);cols=10
    thumbs=[cv2.copyMakeBorder(t,0,H-t.shape[0],0,0,cv2.BORDER_CONSTANT) for t in thumbs]
    while len(thumbs)%cols: thumbs.append(np.zeros_like(thumbs[0]))
    cv2.imwrite(f"/tmp/pose_{start}.jpg",np.vstack([np.hstack(thumbs[r:r+cols]) for r in range(0,len(thumbs),cols)]))
