"""PDF report."""
def make_report(events,query,out):
 from reportlab.lib.pagesizes import A4
 from reportlab.pdfgen import canvas
 c=canvas.Canvas(out,pagesize=A4);y=800;c.setFont("Helvetica-Bold",16);c.drawString(40,y,"AI CCTV Investigation Report");y-=30;c.setFont("Helvetica",11);c.drawString(40,y,f"Query: {query}  Events: {len(events)}");y-=30
 for e in events:
  c.drawString(40,y,f"{e['timestamp_sec']:.1f}s {e['camera_id']} {e['object_type']} track={e['track_id']} conf={e['confidence']}");y-=18
  if y<40: c.showPage();y=800;c.setFont("Helvetica",11)
 c.save();return out
