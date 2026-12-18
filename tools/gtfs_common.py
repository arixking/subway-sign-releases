"""Shared helpers for the GTFS table builders."""
import csv, io, pathlib, subprocess, zipfile

URL = "https://rrgtfsfeeds.s3.amazonaws.com/gtfs_subway.zip"
# Same feed plus service changes (planned work) for the next 7 days; updated hourly
SUPPLEMENTED_URL = "https://rrgtfsfeeds.s3.amazonaws.com/gtfs_supplemented.zip"
ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache" / "gtfs_subway.zip"


def open_gtfs(path=None, refresh=False, url=URL):
    """The MTA's static subway GTFS, downloaded once into tools/.cache."""
    p = pathlib.Path(path) if path else CACHE.with_name(url.rsplit("/", 1)[1])
    if not path and (refresh or not p.exists()):
        p.parent.mkdir(parents=True, exist_ok=True)
        print("downloading", url)
        subprocess.run(["curl", "-fsSL", "-o", str(p), url], check=True)
    return zipfile.ZipFile(p)


def rows(z, name):
    with z.open(name) as f:
        yield from csv.DictReader(io.TextIOWrapper(f, "utf-8-sig"))


def route_char(route_id):
    """GTFS route_id -> the one character the sign draws ("" = skip)."""
    if route_id in ("GS", "FS", "H"):
        return "S"
    if route_id == "SI":
        return ""
    return route_id[0]


def c_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
