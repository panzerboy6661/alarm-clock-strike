import os
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
excuse = "My alarm clock went on strike, so my dreams held a sit-in and refused to let me leave."
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(excuse + "\n")
