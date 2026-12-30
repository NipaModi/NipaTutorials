#!/usr/bin/env python3
"""Finalize URL-dependent SEO files for the public Nipa Tutorials website."""
import argparse, datetime, html, json, re
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

def date_value(value):
    return datetime.date.fromisoformat(value).isoformat()

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("url",help="Actual HTTPS website homepage URL, e.g. a GitHub Pages project URL")
parser.add_argument("--published",type=date_value,help="Actual first publication date (optional)")
parser.add_argument("--modified",type=date_value,help="Actual content modification date, if changed")
args=parser.parse_args()
parsed=urlsplit(args.url)
if parsed.scheme!="https" or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.path.endswith(".html") or any(c.isspace() for c in args.url):
    parser.error("Enter the genuine HTTPS website root URL without a filename, query or fragment.")
if "YOUR-" in args.url.upper() or parsed.hostname in ["example.com","www.example.com"]:
    parser.error("Replace the example with your actual public site URL.")
base=args.url.rstrip("/")+"/"
root=Path(__file__).resolve().parent
index=root/"index.html"
s=index.read_text(encoding="utf-8")
pattern=r'(<script type="application/ld\+json" id="site-schema">\s*)(.*?)(\s*</script>)'
m=re.search(pattern,s,re.S)
if not m:raise SystemExit("Missing site schema.")
data=json.loads(m.group(2))
def absolute_ref(value):
    if isinstance(value,dict):
        return {k:(base+x[x.index("#"):] if k=="@id" and isinstance(x,str) and "#" in x else absolute_ref(x)) for k,x in value.items()}
    if isinstance(value,list):return [absolute_ref(x) for x in value]
    return value
data=absolute_ref(data)
modified=None
for item in data["@graph"]:
    if item["@type"]=="WebSite":
        item["url"]=base
    if item["@type"]=="WebPage":
        item["url"]=base
        if args.modified:item["dateModified"]=args.modified
        if args.published:item["datePublished"]=args.published
        if item.get("datePublished") and item["datePublished"]>item["dateModified"]:
            # Actual publication occurred after the content was first written.
            item["dateModified"]=item["datePublished"]
        modified=item["dateModified"]
        published=item.get("datePublished")
    if "#organization" in item.get("@id",""):item["url"]=base
s=s[:m.start(2)]+json.dumps(data,ensure_ascii=False,indent=2)+s[m.end(2):]
s=re.sub(r'\n?<!-- SEO-URL-START -->.*?<!-- SEO-URL-END -->','',s,flags=re.S)
escaped=html.escape(base,quote=True)
block=f'<!-- SEO-URL-METADATA -->\n<!-- SEO-URL-START -->\n<link rel="canonical" href="{escaped}">\n<meta property="og:url" content="{escaped}">\n<!-- SEO-URL-END -->'
s=s.replace("<!-- SEO-URL-METADATA -->",block,1)
def human_date(d):
    value=datetime.date.fromisoformat(d)
    return f"{value.day} {value.strftime('%B %Y')}"
s=re.sub(r'<time id="updated-date" datetime="[^"]+">.*?</time>',f'<time id="updated-date" datetime="{modified}">{human_date(modified)}</time>',s)
if published:
    s=re.sub(r'<span id="published-date">.*?</span>',f'<span id="published-date"> First published <time datetime="{published}">{human_date(published)}</time>.</span>',s)
index.write_text(s,encoding="utf-8")
ns="http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("",ns)
urlset=ET.Element(f"{{{ns}}}urlset")
entry=ET.SubElement(urlset,f"{{{ns}}}url")
ET.SubElement(entry,f"{{{ns}}}loc").text=base
ET.SubElement(entry,f"{{{ns}}}lastmod").text=modified
ET.ElementTree(urlset).write(root/"sitemap.xml",encoding="utf-8",xml_declaration=True)
robots=root/"robots.txt"
lines=[x for x in robots.read_text(encoding="utf-8").splitlines() if not x.lower().startswith("sitemap:")]
robots.write_text("\n".join(lines).rstrip()+"\n\nSitemap: "+base+"sitemap.xml\n",encoding="utf-8")
for name in ("llms.txt","llm.txt","llms-full.txt","about.md"):
    file=root/name
    if not file.exists():continue
    body=file.read_text(encoding="utf-8")
    body=re.sub(r"Website content updated \d{4}-\d{2}-\d{2}",f"Website content updated {modified}",body)
    body=re.sub(r"\n?Public website: https://[^\n]+\n","\n",body)
    body=body.replace("# Nipa Tutorials\n","# Nipa Tutorials\n\nPublic website: "+base+"\n",1)
    if published:
        body=body.replace("No publication date has been supplied.","First published "+published+".")
    file.write_text(body,encoding="utf-8")
print("Generated sitemap.xml and canonical metadata for",base)
if parsed.path.strip("/"):
    print("NOTE: A project-path robots.txt is not the host-root policy. Check",parsed.scheme+"://"+parsed.netloc+"/robots.txt")
