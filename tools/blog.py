import re, json, os
D='https://littleitalysmokevape.com'
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
home=open('index.html').read()
style=re.search(r'<style>.*?</style>',home,re.S).group(0)
fonts='\n'.join(re.findall(r'<link rel="preconnect"[^>]*>|<link href="https://fonts[^>]*>',home))
header=re.search(r'<header>.*?</header>',home,re.S).group(0)
footer=re.search(r'<footer>.*?</footer>',home,re.S).group(0)
gate=re.search(r'<div id="gate".*?</script>\n',home,re.S).group(0)
if '/blog/' not in footer:
    footer=footer.replace('Near the airport</a></nav>','Near the airport</a><a href="/blog/" style="text-decoration:none;display:inline-flex;align-items:center;min-height:44px">Blog</a></nav>')
ART_CSS='<style>.art{max-width:720px}.art h2{font-family:\'Big Shoulders Display\',Impact,sans-serif;text-transform:uppercase;font-weight:900;font-size:40px;line-height:.95;margin:48px 0 12px}.art p,.art li{font-size:18px;line-height:1.65;color:#E4DFD5}.art a{color:#3DB2FF}.art a.btn{color:#0F0E0C}.art ul{padding-left:22px}.cta{margin-top:48px;padding:28px;border:1px solid #3A3832;background:#1A1916}.cta p{margin:0 0 16px}</style>'
def shell(url,title,desc,ld,body,img=None):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0F0E0C">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Little Italy Smoke &amp; Vape">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{D}/images/{img or 'share.jpg'}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{fonts}
<script type="application/ld+json">
{json.dumps(ld,indent=1,ensure_ascii=False)}
</script>
{style}
{ART_CSS}
</head>
<body>
{header}
<main>
{body}
</main>
{footer}
{gate}</body>
</html>
'''
def post(slug,title,h1,desc,date,img,img_alt,paras,cta_text,cta_href,cta_label,sources):
    url=f'{D}/blog/{slug}/'
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"BlogPosting","headline":h1,"description":desc,"datePublished":date,"dateModified":date,"url":url,"mainEntityOfPage":url,"image":f'{D}/images/{img}',
       "author":{"@type":"Organization","name":"Little Italy Smoke & Vape","url":f'{D}/'},"publisher":{"@id":f'{D}/#store'}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":f'{D}/'},{"@type":"ListItem","position":2,"name":"Blog","item":f'{D}/blog/'},{"@type":"ListItem","position":3,"name":h1,"item":url}]}]}
    src=''
    if sources: src='<p class="muted" style="font-size:14px;margin-top:32px">Sources: '+' · '.join(f'<a href="{u}" rel="nofollow noopener">{n}</a>' for n,u in sources)+'</p>'
    body=f'''<article class="wrap art" style="padding-top:64px;padding-bottom:96px">
<p class="mono muted" style="font-size:13px"><a href="/blog/" style="color:inherit">Blog</a> · <time datetime="{date}">{__import__("datetime").date.fromisoformat(date).strftime("%B %-d, %Y")}</time></p>
<h1 class="disp" style="font-size:clamp(48px,7vw,88px);margin:16px 0 32px">{h1}</h1>
<img src="/images/{img.rsplit('.',1)[0]}.webp" alt="{img_alt}" width="900" height="600" style="width:100%;height:auto;max-height:420px;object-fit:cover;border:1px solid #2A2824;margin-bottom:32px" loading="lazy">
{paras}
<div class="cta"><p>{cta_text}</p><a class="btn btn-accent" href="{cta_href}">{cta_label}</a></div>
{src}
</article>'''
    os.makedirs(f'blog/{slug}',exist_ok=True)
    open(f'blog/{slug}/index.html','w').write(shell(url,title,desc,ld,body,img))
    return dict(slug=slug,h1=h1,desc=desc,date=date)
def index(posts):
    url=f'{D}/blog/'
    ld={"@context":"https://schema.org","@type":"Blog","name":"Little Italy Smoke & Vape Blog","url":url,"publisher":{"@id":f'{D}/#store'},
        "blogPost":[{"@type":"BlogPosting","headline":p['h1'],"url":f"{D}/blog/{p['slug']}/","datePublished":p['date']} for p in posts]}
    items='\n'.join(f'<article style="padding:28px 0;border-top:1px solid #3A3832"><h2 class="disp" style="font-size:36px;margin:0 0 10px"><a href="/blog/{p["slug"]}/" style="text-decoration:none">{p["h1"]}</a></h2><p class="muted" style="margin:0">{p["desc"]}</p></article>' for p in posts)
    body=f'<div class="wrap art" style="padding-top:64px;padding-bottom:96px"><h1 class="disp" style="font-size:clamp(56px,8vw,104px);margin:0 0 32px">The Little Italy, San Diego blog.</h1><p class="lede">Local tips from the 24-hour corner of Little Italy, San Diego.</p>{items}</div>'
    open('blog/index.html','w').write(shell(url,'Blog | Little Italy Smoke &amp; Vape, San Diego','Local tips from the 24-hour smoke shop and market in Little Italy, San Diego: late nights, the airport, lottery and more.',ld,body))
def relink_footers():
    for root,_,files in os.walk('.'):
        if '.git' in root: continue
        for f in files:
            if f=='index.html' and not root.startswith('./blog'):
                p=os.path.join(root,f); s=open(p).read()
                if '/blog/' not in s:
                    s=s.replace('Near the airport</a></nav>','Near the airport</a><a href="/blog/" style="text-decoration:none;display:inline-flex;align-items:center;min-height:44px">Blog</a></nav>')
                    open(p,'w').write(s)
def lastmod(path):
    import subprocess, datetime
    dirty=subprocess.run(['git','status','--porcelain','--',path],capture_output=True,text=True).stdout.strip()
    d=subprocess.run(['git','log','-1','--format=%cs','--',path],capture_output=True,text=True).stdout.strip()
    return datetime.date.today().isoformat() if (dirty or not d) else d
def sitemap():
    urls=[]
    for root,_,files in os.walk('.'):
        if '.git' in root: continue
        if 'index.html' in files: urls.append(root[2:]+'/' if root!='.' else '')
    urls=sorted(urls,key=lambda u:(u.count('/'),u))
    open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url>\n    <loc>{D}/{u}</loc>\n    <lastmod>{lastmod(u+"index.html")}</lastmod>\n  </url>\n' for u in urls)+'</urlset>\n')
    return urls

def rebuild_index():
    posts=[]
    for d in sorted(os.listdir('blog')):
        p=os.path.join('blog',d,'index.html')
        if not os.path.isfile(p): continue
        s=open(p).read()
        for j in re.findall(r'ld\+json">(.*?)</script>',s,re.S):
            for g in json.loads(j).get('@graph',[]):
                if g.get('@type')=='BlogPosting':
                    posts.append(dict(slug=d,h1=g['headline'],desc=g['description'],date=g['datePublished']))
    posts.sort(key=lambda p:p['date'],reverse=True)
    index(posts); return posts

if __name__=='__main__':
    print(rebuild_index()); relink_footers(); print(sitemap())
