#!/usr/bin/env python3
"""reservoir - Reservoir sampling from stream. Zero deps."""
import sys,random
def main():
    k=int(sys.argv[1]) if len(sys.argv)>1 else 10
    reservoir=[]
    for i,line in enumerate(sys.stdin):
        if i<k:reservoir.append(line.rstrip())
        else:
            j=random.randint(0,i)
            if j<k:reservoir[j]=line.rstrip()
    for item in reservoir:print(item)
if __name__=='__main__':main()
