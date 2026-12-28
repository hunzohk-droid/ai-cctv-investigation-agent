"""YOLO detection + IoU tracking."""
def _iou(a,b):
 ix=max(0,min(a[2],b[2])-max(a[0],b[0]));iy=max(0,min(a[3],b[3])-max(a[1],b[1]));inter=ix*iy
 if not inter: return 0.0
 return inter/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter)
class IoUTracker:
 def __init__(self,th=0.3): self.tracks={};self.next_id=1;self.th=th
 def update(self,dets):
  for d in dets:
   best=None;score=self.th
   for tid,t in self.tracks.items():
    if t["object_type"]==d["object_type"] and _iou(d["bbox"],t["bbox"])>score: best,score=tid,_iou(d["bbox"],t["bbox"])
   if best is None: best=self.next_id;self.next_id+=1
   self.tracks[best]=d;d["track_id"]=best
  return dets
def detect_video(path,frame_step=5,conf=0.35):
 import cv2
 from ultralytics import YOLO
 model=YOLO("yolov8n.pt");cap=cv2.VideoCapture(path);fps=cap.get(cv2.CAP_PROP_FPS) or 25;tracker=IoUTracker();n=0
 while True:
  ok,frame=cap.read()
  if not ok: break
  n+=1
  if n%frame_step: continue
  r=model(frame,conf=conf,verbose=False)[0];dets=[]
  for box in r.boxes: dets.append({"object_type":r.names[int(box.cls[0])],"confidence":float(box.conf[0]),"bbox":[float(v) for v in box.xyxy[0]]})
  yield n/fps,tracker.update(dets)
 cap.release()
