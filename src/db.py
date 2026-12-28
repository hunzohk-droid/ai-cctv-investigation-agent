"""SQLite event index."""
import sqlite3
SCHEMA="CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT,camera_id TEXT,timestamp_sec REAL,object_type TEXT,track_id INTEGER,confidence REAL,bbox TEXT,video_path TEXT);"
def connect(p):
 c=sqlite3.connect(p);c.row_factory=sqlite3.Row;c.execute(SCHEMA);return c
def insert_event(c,camera,ts,obj,track_id=None,confidence=None,bbox=None,video_path=None):
 cur=c.execute("INSERT INTO events(camera_id,timestamp_sec,object_type,track_id,confidence,bbox,video_path) VALUES(?,?,?,?,?,?,?)",(camera,float(ts),obj,track_id,confidence,str(bbox),video_path));c.commit();return cur.lastrowid
def search_events(c,objs,limit=100):
 if not objs: rows=c.execute("SELECT * FROM events ORDER BY timestamp_sec LIMIT ?",(limit,)).fetchall()
 else:
  m=",".join("?"*len(objs));rows=c.execute(f"SELECT * FROM events WHERE object_type IN({m}) ORDER BY timestamp_sec LIMIT ?",(*objs,limit)).fetchall()
 return [dict(r) for r in rows]
