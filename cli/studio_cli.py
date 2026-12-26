import json, sys, os
DB = os.path.join(os.path.dirname(__file__), '../backend/db.json')
if not os.path.exists(DB): open(DB,'w').write('{"tasks":[],"links":[]}')
d = json.load(open(DB))
if len(sys.argv)>2 and sys.argv[1]=="add":
    d["tasks"].append({"id":len(d["tasks"])+1,"title":" ".join(sys.argv[2:]),"status":"Active"})
    json.dump(d, open(DB,'w'), indent=2); print("Added!")
else:
    for t in d["tasks"]: print(f"[{t['id']}] {t['title']} ({t['status']})")
