import os
os.umask(0o022)
d=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(d,mode=0o755,exist_ok=True)
p=os.path.join(d,"entry.txt")
with open(p,"w",encoding="utf-8") as f:
    f.write("With deepest apologies, I accidentally deleted production; please let me spend the night restoring it row by row — I'll bring tea, biscuits, and no excuses.\n")
os.chmod(p,0o644)
