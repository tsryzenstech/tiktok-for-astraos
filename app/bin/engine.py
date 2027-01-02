#!/usr/bin/env python3
"""The engine of TikTok (for astraOS): asked and answered in lines of JSON over a pipe.

{"id": 1, "do": "who", "u": "…"} comes in, {"id": 1, "is": …} or {"id": 1, "wrong": "…"} goes out.
It reads the pages that TikTok makes for showing profiles, hashtags and videos on other sites (its embeds, see
developers.tiktok.com/doc/embed-creator-profiles), without an account. It keeps nothing on the disk.
"""
import json, re, sys, threading, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

AGENT = "Mozilla/5.0 (X11; Linux) tiktok-for-astraos/2.4"
lock, kept, busy = threading.Lock(), {}, {}
KEEP = 600


def tell(o):
    with lock: sys.stdout.write(json.dumps(o, ensure_ascii=False) + "\n"); sys.stdout.flush()


def web(u, wait=15):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": AGENT}), timeout=wait) as a: return a.read().decode("utf-8", "replace")


def page(p):
    """One embed, and only once in ten minutes."""
    with lock: g = busy.setdefault(p, threading.Lock())
    with g:
        if p in kept and time.time() - kept[p][0] < KEEP: return kept[p][1]
        m = re.search(r'<script id="__FRONTITY_CONNECT_STATE__"[^>]*>(.*?)</script>', web("https://www.tiktok.com" + p), re.S)
        if not m: raise ValueError("TikTok gives this only on its own site")
        r = next((v for v in json.loads(m[1])["source"]["data"].values() if isinstance(v, dict) and "videoList" in v), None)
        if not r or r.get("isError"): raise ValueError("There is nothing here")
        kept[p] = (time.time(), r)
        if len(kept) > 300: kept.pop(next(iter(kept)))
        return r


def video(v, who=None):
    n = v.get("authorUniqueId") or (who or {}).get("id") or ""
    return {"id": v["id"], "text": v.get("desc") or "", "who": n, "name": (who or {}).get("name") or n, "face": (who or {}).get("face") or "", "sure": (who or {}).get("sure") or False, "pic": v.get("originCoverUrl") or v.get("coverUrl") or "", "play": v.get("playAddr") or "", "plays": v.get("playCount") or 0, "w": v.get("width") or 0, "h": v.get("height") or 0, "at": int(v["id"]) >> 32 if v["id"].isdigit() else 0}


def who(u):
    u = u.strip().lstrip("@").lower()
    if not re.fullmatch(r"[\w.]{1,40}", u): raise ValueError("There is no such profile")
    r = page("/embed/@" + u); i = r.get("userInfo") or {}
    if not i.get("uniqueId"): raise ValueError("There is no such profile")
    w = {"id": i["uniqueId"], "name": i.get("nickname") or i["uniqueId"], "face": i.get("avatarThumbUrl") or "", "sure": bool(i.get("verified")), "fans": i.get("followerCount") or 0, "hearts": i.get("heartCount") or 0, "follows": i.get("followingCount") or 0, "about": i.get("signature") or "", "shut": bool(i.get("privateAccount"))}
    return {**w, "list": [video(v, w) for v in r["videoList"] if not v.get("privateItem")]}


def tag(t):
    t = re.sub(r"[^\w]", "", t.lower())
    if not t: raise ValueError("There is nothing here")
    r = page("/embed/tag/" + urllib.parse.quote(t)); i = r.get("embedInfo") or {}
    return {"tag": t, "views": int(i.get("viewCount") or 0), "count": int(i.get("videoCount") or 0), "pic": i.get("coverUrl") or "", "about": i.get("description") or "", "list": [video(v) for v in r["videoList"]]}


def feed(us, ts):
    """The videos of those one follows and of the hashtags one likes, taken in turn, the newest of each first."""
    def one(f, x):
        try: return [v for v in f(x)["list"] if v["play"]]
        except Exception as e: return e
    with ThreadPoolExecutor(5) as p: l = [f.result() for f in [p.submit(one, who, u) for u in us] + [p.submit(one, tag, t) for t in ts]]
    good = [sorted(x, key=lambda v: -v["at"]) for x in l if isinstance(x, list) and x]
    if not good and l:
        bad = next((x for x in l if isinstance(x, Exception)), None)
        if bad: raise bad
    o, seen = [], set()
    for i in range(max(map(len, good), default=0)):
        for x in good:
            if i < len(x) and x[i]["id"] not in seen: seen.add(x[i]["id"]); o.append(x[i])
    return o


def fresh(v):
    """The address of a video runs out after a while: here is a new one."""
    u = (v.get("who") or "").lower()
    for p in ("/embed/@" + u, "/embed/tag/" + (v.get("tag") or "")): kept.pop(p, None)
    for x in who(u)["list"]:
        if x["id"] == v["id"] and x["play"]: return x["play"]
    raise ValueError("TikTok gives this video only on its own site")


def look(u):
    """An address of TikTok, from a message or from where one searches: a video, somebody, a hashtag, or a page that only the site has."""
    if re.match(r"https?://((vm|vt)\.tiktok\.com|(www\.)?tiktok\.com/t)/", u):
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": AGENT}), timeout=15) as a: u = a.geturl()
    # (computers get only the newest videos of somebody from TikTok: any other opens as its own page)
    if m := re.search(r"tiktok\.com/@([\w.]+)/(?:video|photo)/(\d+)", u):
        try: v = next((v for v in who(m[1])["list"] if v["id"] == m[2] and v["play"]), None)
        except Exception: v = None
        return {"video": v, "url": u, "who": m[1]}
    if m := re.search(r"tiktok\.com/@([\w.]+)/?(?:[?#]|$)", u): return {"who": m[1]}
    if m := re.search(r"tiktok\.com/tag/([^/?#]+)", u): return {"tag": urllib.parse.unquote(m[1])}
    return {"url": u}


DO = {"who": lambda q: who(q["u"]), "tag": lambda q: tag(q["t"]), "feed": lambda q: feed(q.get("us") or [], q.get("ts") or []), "fresh": lambda q: fresh(q["v"]), "look": lambda q: look(q["u"]), "forget": lambda q: kept.clear()}


def answer(q):
    try: tell({"id": q.get("id"), "is": DO[q["do"]](q)})
    except urllib.error.HTTPError as e: tell({"id": q.get("id"), "wrong": "There is no such profile" if e.code in (400, 404) else f"TikTok says {e.code}"})
    except Exception as e: tell({"id": q.get("id"), "wrong": str(e) or type(e).__name__})


if __name__ == "__main__":
    import os
    with ThreadPoolExecutor(6) as p:
        for l in sys.stdin:
            try: q = json.loads(l)
            except ValueError: continue
            p.submit(answer, q)
        p.shutdown(wait=False, cancel_futures=True); os._exit(0)
