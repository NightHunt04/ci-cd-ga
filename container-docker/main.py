import os, datetime as dt

name = os.getenv("INPUT_NAAM", "duniya")

greeting = f"Hey, {name}, abhi time h {dt.datetime.now(dt.timezone.utc).isoformat()}"
print(greeting)
print(f"::notice file=main.py,line=7::{greeting}")

with open(os.environ["GITHUB_OUTPUT"], "a") as f:
    f.write(f"greeting={greeting}\n")