# Deadpan Forecasts for Cities That Do Not Exist — make.fun entry.
# The forecast line below is written out to entry.txt when run.
# It honours MAKEFUN_OUTPUT_DIR and defaults to /output otherwise.
# Only the standard library is used; no network, no randomness.

import os

FORECAST = "In Blorptown, expect light confetti drizzle, a high of 61, and a 90 percent chance the mayor's umbrella parade is cancelled again."

if FORECAST == "" or FORECAST.find("\n") >= 0:
    raise SystemExit("forecast must be one non-empty line")

outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(outdir, exist_ok=True)
# No trailing newline: the file holds exactly the forecast line.
outfile = open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8")
outfile.write(FORECAST)
outfile.close()
