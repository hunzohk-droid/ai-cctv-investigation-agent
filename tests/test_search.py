import os,sys,tempfile
sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
from src import db as dbmod
from src.detect import IoUTracker
from src.search import parse_query
assert parse_query("person with black bag")==(["person","handbag"],["black"])
with tempfile.TemporaryDirectory() as t:
 c=dbmod.connect(os.path.join(t,"e.db"));dbmod.insert_event(c,"CAM-01",12.5,"person",1,0.91);assert len(dbmod.search_events(c,["person"]))==1
tr=IoUTracker();a=tr.update([{"object_type":"person","bbox":[0,0,100,200]}]);b=tr.update([{"object_type":"person","bbox":[5,0,105,200]}]);assert a[0]["track_id"]==b[0]["track_id"]
print("All tests passed.")
