"""Query parsing."""
ALIASES={"person":"person","man":"person","woman":"person","boy":"person","girl":"person","bag":"handbag","handbag":"handbag","backpack":"backpack","car":"car","vehicle":"car","truck":"truck","bus":"bus","dog":"dog","cat":"cat","phone":"cell phone","laptop":"laptop"}
COLOURS={"black","white","red","blue","green","yellow","grey","gray"}
def parse_query(q):
 objs=[];cols=[]
 for w in q.lower().split():
  w=w.strip(".,!?")
  if w in ALIASES and ALIASES[w] not in objs: objs.append(ALIASES[w])
  if w in COLOURS and w not in cols: cols.append(w)
 return objs,cols
