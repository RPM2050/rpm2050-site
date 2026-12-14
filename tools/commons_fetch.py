"""Eng 02 (G-RPM-BITTERROOT-1213): list Bitterroot photos on Wikimedia Commons with their license metadata,
and download the chosen ones (tools/commons_pick.txt) at web size. Only freely licensed files are kept:
Public domain, CC0, CC BY, CC BY-SA. Credits written to img/credits.json."""
import json, os, re, sys, urllib.request, urllib.parse, time
API="https://commons.wikimedia.org/w/api.php"; UA={"User-Agent":"RPM2050-site-build/1.0 (rob@rpm2050.com)"}
def get(params):
    params=dict(params,format="json",formatversion="2"); url=API+"?"+urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return json.load(r)
def info(titles):
    out=[]
    for i in range(0,len(titles),40):
        d=get({"action":"query","titles":"|".join(titles[i:i+40]),"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":2400})
        for p in d["query"].get("pages",[]):
            ii=(p.get("imageinfo") or [{}])[0]; m=ii.get("extmetadata",{}); g=lambda k:re.sub("<[^>]+>","",m.get(k,{}).get("value","")).strip()
            out.append({"title":p["title"],"w":ii.get("width"),"h":ii.get("height"),"thumb":ii.get("thumburl"),"page":ii.get("descriptionurl"),
              "license":g("LicenseShortName"),"licenseUrl":g("LicenseUrl"),"artist":g("Artist"),"credit":g("Credit"),"desc":g("ImageDescription")[:300],"date":g("DateTimeOriginal")[:20]})
    return out
FREE=re.compile(r"public domain|^pd|cc0|cc by(-sa)? \d|cc-by",re.I)
mode=sys.argv[1]
if mode=="list":
    cats=["Category:Bitterroot Valley","Category:Bitterroot Range","Category:Bitterroot River","Category:Bitterroot National Forest","Category:Florence, Montana","Category:Ravalli County, Montana","Category:Blodgett Canyon","Category:Trapper Peak"]
    titles=set(open("tools/commons_named.txt").read().split("\n"))-{""}
    for c in cats:
        try:
            d=get({"action":"query","list":"categorymembers","cmtitle":c,"cmtype":"file","cmlimit":200})
            titles|={x["title"] for x in d["query"]["categorymembers"]}
        except Exception as e: print("cat fail",c,e)
        time.sleep(1)
    rows=[r for r in info(sorted(titles)) if r["w"]]
    for r in rows: r["free"]=bool(FREE.search(r["license"]))
    json.dump(sorted(rows,key=lambda r:(not r["free"],-(r["w"] or 0))),open("tools/commons_candidates.json","w"),indent=1,ensure_ascii=False)
    print(len(rows),"candidates")
else:
    picks=[l.split("|") for l in open("tools/commons_pick.txt").read().split("\n") if l.strip()]
    rows={r["title"]:r for r in info([p[0] for p in picks])}; os.makedirs("img/photo",exist_ok=True); credits=[]
    for title,slug in picks:
        r=rows[title]
        if not FREE.search(r["license"]): print("SKIP not free",title,r["license"]); continue
        with urllib.request.urlopen(urllib.request.Request(r["thumb"],headers=UA),timeout=120) as f: open(f"img/photo/{slug}-orig.jpg","wb").write(f.read())
        credits.append({"file":f"img/photo/{slug}","title":title,"page":r["page"],"license":r["license"],"licenseUrl":r["licenseUrl"],"artist":r["artist"],"credit":r["credit"],"desc":r["desc"]})
        time.sleep(1)
    json.dump(credits,open("img/credits.json","w"),indent=1,ensure_ascii=False); print(len(credits),"downloaded")
