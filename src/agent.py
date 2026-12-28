"""CLI: index/search/export/report"""
import argparse,subprocess,sys
from . import db as dbmod
from .search import parse_query
def main():
 p=argparse.ArgumentParser();s=p.add_subparsers(dest="cmd",required=True)
 a=s.add_parser("index");a.add_argument("--video",required=True);a.add_argument("--camera",default="CAM-01");a.add_argument("--db",default="events.db");a.add_argument("--frame-step",type=int,default=5)
 a=s.add_parser("search");a.add_argument("--db",default="events.db");a.add_argument("--query",required=True);a.add_argument("--limit",type=int,default=100)
 a=s.add_parser("export");a.add_argument("--video",required=True);a.add_argument("--at",type=float,required=True);a.add_argument("--before",type=float,default=5);a.add_argument("--after",type=float,default=10);a.add_argument("--out",default="clip.mp4")
 a=s.add_parser("report");a.add_argument("--db",default="events.db");a.add_argument("--query",required=True);a.add_argument("--limit",type=int,default=100);a.add_argument("--out",default="report.pdf")
 args=p.parse_args()
 if args.cmd=="index":
  from .detect import detect_video;conn=dbmod.connect(args.db);n=0
  for ts,dets in detect_video(args.video,args.frame_step):
   for d in dets: dbmod.insert_event(conn,args.camera,ts,d["object_type"],d.get("track_id"),d["confidence"],d["bbox"],args.video);n+=1
  print(f"Indexed {n} events")
 elif args.cmd=="export":
  subprocess.run(["ffmpeg","-y","-ss",str(max(0,args.at-args.before)),"-i",args.video,"-t",str(args.before+args.after),"-c","copy",args.out],check=True);print(args.out)
 else:
  conn=dbmod.connect(args.db);objs,cols=parse_query(args.query);events=dbmod.search_events(conn,objs,args.limit)
  if args.cmd=="search":
   for e in events: print(e)
   print(len(events),"matching")
  else:
   from .report import make_report;make_report(events,args.query,args.out);print(args.out)
if __name__=="__main__": main()
