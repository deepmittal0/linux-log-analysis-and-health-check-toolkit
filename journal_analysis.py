import argparse
import json
from collections import defaultdict
def summarize(lines):
    out=defaultdict(lambda:{"entries":0,"errors":0})
    for line in lines:
        if not line.strip(): continue
        event=json.loads(line)
        unit=event.get("_SYSTEMD_UNIT","unknown")
        priority=int(event.get("PRIORITY",6))
        if not 0<=priority<=7: raise ValueError("Invalid syslog priority")
        out[unit]["entries"]+=1
        out[unit]["errors"]+=int(priority<=3)
    return dict(out)
def main():
    p=argparse.ArgumentParser();p.add_argument("file",nargs="?");a=p.parse_args()
    if a.file:
        with open(a.file) as f: result=summarize(f)
    else: result=summarize(['{"_SYSTEMD_UNIT":"api.service","PRIORITY":"3"}'])
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
