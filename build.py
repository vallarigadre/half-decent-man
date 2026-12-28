import os, datetime, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "dist")
shutil.rmtree(ROOT, ignore_errors=True)
shutil.copytree(os.path.join(HERE, "static"), ROOT)
LINKS = json.load(open(os.path.join(HERE, "links.json")))

def L(slug, pid, default):
    u = (LINKS.get(slug) or {}).get(pid, "")
    return u if u.startswith("https://") else default

SITE = "https://halfdecentman.com"
STORE = "https://www.amazon.com/stores/page/E6ECDA05-8558-4A41-BE1B-2CF986C3284A?tag=halfdecentman-20"

def page(title, desc, body, path, active="", img="/images/grinch-hero.jpg", theme=""):
    nav = [("Style", "/style/"), ("Grooming", "/grooming/"), ("Hobbies", "/hobbies/"), ("Hosting", "/hosting/"), ("About", "/about/")]
    links = "".join(f'<a href="{u}"{" class=on" if n == active else ""}>{n}</a>' for n, u in nav)
    year = datetime.date.today().year
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M8HY6Z0QJQ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-M8HY6Z0QJQ');</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Half Decent Man">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,500;0,600;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets.css">
</head>
<body{' class="' + theme + '"' if theme else ''}>
<header class="top"><div class="wrap">
<a class="logo" href="/">Half Decent <span>Man</span></a>
<button class="menu-btn" type="button" aria-label="Menu" onclick="this.closest('.top').classList.toggle('open')"><span></span><span></span><span></span></button>
<nav>{links}</nav>
</div></header>
{body}
<footer><div class="wrap">
<div>&copy; {year} Half Decent Man. Dress better. Host better. Mostly.</div>
<div><a href="/about/">About</a> &nbsp;·&nbsp; <a href="/about/#disclosure">Affiliate disclosure</a> &nbsp;·&nbsp; <a href="/privacy/">Privacy policy</a></div>
</div></footer>
<script>document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.href;if(/amazon\\.com|amzn\\.to|a\\.co\\//.test(h)&&window.gtag){{gtag('event','affiliate_click',{{link_url:h,link_text:(a.innerText||'').trim().slice(0,100),page_path:location.pathname}});}}}});</script>
<script defer src="https://blog.thebookishgirl.in/t.js" data-site="hdm" data-endpoint="https://blog.thebookishgirl.in/api/t"></script>
<script>(function(){{var c=document.querySelectorAll(".prod-img[data-asin]");if(!c.length||!window.fetch)return;var a=[];c.forEach(function(e){{a.indexOf(e.dataset.asin)<0&&a.push(e.dataset.asin)}});for(var k=0;k<a.length;k+=10)fetch("/api/covers?asins="+a.slice(k,k+10).join(",")).then(function(r){{return r.ok?r.json():{{}}}}).then(function(m){{c.forEach(function(e){{var u=m[e.dataset.asin];if(!u||e.firstChild)return;var i=new Image();i.onload=function(){{i.alt="";e.appendChild(i);e.closest(".prod").classList.add("has-img")}};i.src=u}})}})["catch"](function(){{}})}})();</script>
</body>
</html>
"""

def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(html)

from posts import POSTS, amz
from picks import pick, dp
from expand import EXP

def prod_card(label, name, why, href, asin, solid=True):
    btn = "btn" if solid else "btn ghost"
    why_html = f'<span class="why">{why}</span>' if why else ""
    return (f'<div class="prod"><a class="prod-img" data-asin="{asin}" href="{href}" target="_blank" rel="nofollow sponsored noopener" aria-hidden="true" tabindex="-1"></a>'
            f'<div class="prod-info"><span class="best">{label}</span><strong>{name}</strong>{why_html}'
            f'<a class="{btn}" href="{href}" target="_blank" rel="nofollow sponsored noopener">Check price on Amazon</a></div></div>')

def alt_html(slug, n):
    a = EXP.get(slug, {}).get("alts", {}).get(n)
    if not a:
        return ""
    lab, name, asin, why = a
    return prod_card(lab, name, why, L(slug, f"item-{n}-alt", dp(asin)), asin, solid=False)

def extra_sections(slug):
    e = EXP.get(slug, {})
    out = "".join(f"<h2>{h}</h2>\n{html}\n" for h, html in e.get("sections", []))
    if e.get("faq"):
        out += "<h2>Quick answers</h2>\n" + "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in e["faq"])
        import json as _j
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in e["faq"]]}
        out += '<script type="application/ld+json">' + _j.dumps(ld) + '</script>\n'
    return out

POST_URL = "/posts/grinch-nfl-gift-guide/"
POST_TITLE = "The Grinch x NFL Gift Guide: 9 Picks for the Guy Who Hates Christmas but Loves His Team"
POST_DESC = "The Grinch x NFL collection covers all 32 teams. Here are the 9 best picks, from the ugly holiday sweater to Santa hats and socks, and who each one is for."

def ph(src, alt):
    return f'<figure><div class="ph"><img src="{src}" alt="{alt}" loading="lazy" onerror="this.remove()"></div></figure>'

GRINCH_PICKS = {
    1: ("FOCO NFL Dr Seuss The Grinch Ugly Holiday Crew Neck Sweater", "B0HHQB2BLT"),
    2: ("FOCO NFL The Grinch Stamp Team Logo Hoodie", "B0HQ7BQ667"),
    3: ("FOCO NFL The Grinch Cover Crew Neck Sweatshirt", "B0HPCHG6KB"),
    4: ("FOCO NFL The Grinch Stamp Team Logo T-Shirt", "B0HNTS3GXR"),
    5: ("FOCO NFL Dr Seuss The Grinch Embroidered Santa Hat", "B0HHPPPW51"),
    6: ("FOCO NFL Dr Seuss The Grinch Holiday Crew Socks", "B0HHQ99NKV"),
    7: ("FOCO NFL Dr Seuss The Grinch Plush Bag Charm Keychain", "B0HJ4216XK"),
    8: ("FOCO NFL The Grinch FOOCOOS Plush Bag Charm Blind Box", "B0HHP8KFN8"),
    9: ("FOCO NFL Dr Seuss The Grinch 16 in Plush", "B0HHQ77YSK"),
}

def item(n, name, best, text, tip=None, linkname=None):
    t = f'<p class="tip">Half decent tip: {tip}</p>' if tip else ""
    return f"""<h2>{n}. {name}</h2>
<span class="best">Best for</span>
<p><strong>{best}</strong></p>
<p>{text}</p>
{t}
{prod_card("Our pick", GRINCH_PICKS[n][0], "Choose his team on the Amazon page. Every NFL team is available.", L('grinch-nfl-gift-guide', f'item-{n}', STORE), GRINCH_PICKS[n][1])}"""

items = [
    item(1, "The ugly holiday sweater", "The guy who gets dragged to the ugly sweater party every year and shows up in a plain hoodie.",
         "This is the headline piece. It's loud, it's festive, and it's in his team's colors, so he can call it game-day gear instead of admitting he's dressing up for Christmas. Wear it over a white tee with dark jeans or relaxed chinos so the sweater does all the talking.",
         "size up one if he likes a relaxed fit. Ugly sweaters look better slightly oversized.", "the ugly holiday sweater"),
    item(2, "The Grinch team hoodie", "The Sunday couch guy.",
         "A hoodie is the piece he'll actually wear in January, long after the tree is gone. Throw it on for watch parties, grocery runs and those cold early kickoffs.",
         "pair it with joggers in a matching neutral (black, charcoal or grey) so it reads as an outfit, not pajamas.", "the Grinch team hoodie"),
    item(3, "The crewneck sweatshirt", "The guy who thinks hoodies are for teenagers.",
         "Same team-and-Grinch graphic, cleaner neckline. A crewneck looks more grown up and layers well under a chore coat or a denim jacket.", None, "the crewneck"),
    item(4, "The graphic tee", "Stocking stuffer budgets and warm-weather fans.",
         "The easiest win in the collection. Good for the friend in Miami, Tampa or Arizona who hasn't needed a sweater since 2019.", None, "the graphic tees"),
]
items2 = [
    item(5, "The embroidered Santa hat", "The host of the holiday watch party.",
         "He'll pretend he's wearing it ironically. He's not. Embroidered team details make it feel more like real fan gear and less like a dollar store hat.", None, "the Santa hat"),
    item(6, "The holiday socks", "The coworker gift exchange and Secret Santa.",
         "Low price, zero risk, and every guy needs socks whether he admits it or not. Grab two pairs and keep one for yourself.", None, "the holiday socks"),
    item(7, "The team keychain", "The guy who has everything.",
         "Small enough for a stocking and he'll see it every single day. A quiet way to rep the team without wearing a jersey to work.", None, "the keychains"),
    item(8, "The plush bag charm blind box", "The collector, and anyone who enjoys a surprise.",
         "Blind boxes are having a moment, and FOCO's plush bag charms bring that to football. Clip one on a gym bag or backpack. Buy two and trade with a friend.", None, "the blind boxes"),
    item(9, "The Grinch plush", "The man cave shelf, or the dad shopping for his kid.",
         "Put it next to the TV for luck on game day. If the team loses, blame the Grinch.", None, "the Grinch plush"),
]

post_body = f"""
<article>
<div class="post-head narrow">
<div class="kicker">Style · Gift Guides</div>
<h1>{POST_TITLE}</h1>
<div class="meta">By <a href="/about/#editor">V</a> · December 2026 · 8 min read</div>
</div>
<div class="post-hero"><div class="ph"><img src="/images/grinch-hero.jpg" alt="Man on a leather sofa in a green and red holiday sweater with a Christmas tree behind him" onerror="this.remove()"></div></div>
<div class="post narrow">
<p>Every friend group has one. He skips the office party, rolls his eyes at carols, and says "I don't do Christmas" every single year. Then his team scores and he's hugging strangers.</p>
<p>That guy finally has a collection made for him.</p>
<p>FOCO and Dr. Seuss Enterprises just dropped a Grinch x NFL collaboration covering all 32 teams. It mixes the Grinch, Max and Cindy-Lou Who with official team branding across apparel, plush, socks, hats and small collectibles. It's officially licensed, it's on Amazon, and it's the easiest holiday gift you'll buy this year.</p>
<p>Here's what's worth grabbing, and who each piece is for.</p>
<div class="cta"><p>All 32 teams, one store.</p><a class="btn" href="{L('grinch-nfl-gift-guide', 'collection', STORE)}" target="_blank" rel="nofollow sponsored noopener">Shop the full Grinch x NFL collection</a></div>
<hr>
{"".join(items)}
{ph("/images/grinch-flatlay.jpg", "Flat lay of a green crewneck, dark jeans, boots, red beanie and festive socks on dark wood")}
{"".join(items2)}
{ph("/images/grinch-watch-party.jpg", "Moody living room set up for a holiday football watch party")}
<hr>
<h2>How to wear holiday fan gear without looking like a mascot</h2>
<ul>
<li><strong>Keep it to one loud piece.</strong> Ugly sweater or Santa hat, not both. (Okay, both at the party. Never at brunch.)</li>
<li><strong>Ground it with neutrals.</strong> Dark denim, black joggers, white sneakers or brown boots.</li>
<li><strong>Mind the fit.</strong> Graphic pieces look best with a little room. Tight and festive is a bad combination.</li>
<li><strong>Wear it past December.</strong> Hoodies, crews and tees work all through playoff season.</li>
</ul>
<h2>Throw a Grinch-themed watch party</h2>
<p>If you're hosting the last games before Christmas, the collection does half the decorating for you.</p>
<ul>
<li>Set the Grinch plush on the TV console as the official mascot.</li>
<li>Hand out Santa hats at the door.</li>
<li>Serve something green: jalapeño poppers, guacamole, or a lime margarita pitcher.</li>
<li>Run a small "Grinch of the game" prize for whoever complains the most about the refs.</li>
</ul>
{ph("/images/grinch-snacks.jpg", "Game day snack spread with jalapeño poppers, guacamole and a lime margarita pitcher")}
<hr>
{extra_sections('grinch-nfl-gift-guide')}
<hr>
<h2>The bottom line</h2>
<p>The Grinch x NFL collection is the rare holiday gift that a "not a Christmas person" guy will actually like. Pick his team, pick his vibe, and you're done shopping before halftime.</p>
<div class="cta"><p>Order soon if you need it before Christmas, and check the delivery date on each product page.</p><a class="btn" href="{L('grinch-nfl-gift-guide', 'collection', STORE)}" target="_blank" rel="nofollow sponsored noopener">Shop the full Grinch x NFL collection</a></div>
<p class="disclose">Half Decent Man is reader-supported. As an Amazon Associate, we earn from qualifying purchases at no extra cost to you.</p>
<div class="author-box"><div class="author-mark">V</div><div><span class="best">Written by</span><strong>V, editor of Half Decent Man</strong><p>V spent ten years in fashion buying, sourcing and merchandise planning, including menswear for brands like U.S. Polo Assn. and Flying Machine. She knows what makes something worth the money: fabric, fit, how it's made and what it should cost. <a href="/about/">How we pick products</a></p></div></div>
<!--RELATED-->
</div>
</article>
"""
write("posts/grinch-nfl-gift-guide/index.html", page(POST_TITLE, POST_DESC, post_body, POST_URL, "Style"))


# ---------- generated posts ----------
all_posts = []  # newest first: (url, title, desc, kicker, img, pillars)
for p in POSTS:
    url = f"/posts/{p['slug']}/"
    imgs = [f"/images/{p['slug']}-{i+1}.jpg" for i in range(len(p["images"]))]
    blocks = []
    mid = len(p["items"]) // 2
    for idx, (h, best, text, tip, label, q) in enumerate(p["items"]):
        t = f'<p class="tip">Half decent tip: {tip}</p>' if tip else ""
        mtxt = EXP.get(p['slug'], {}).get("more", {}).get(idx+1)
        more = f"<p>{mtxt}</p>" if mtxt else ""
        pk = pick(p['slug'], f'item-{idx+1}')
        if pk:
            href = L(p['slug'], f'item-{idx+1}', dp(pk[1]))
            pk_html = prod_card("Our pick", pk[0], "", href, pk[1]) + alt_html(p['slug'], idx+1)
        else:
            pk_html = f'<p><a class="btn ghost" href="{L(p["slug"], f"item-{idx+1}", amz(q))}" target="_blank" rel="nofollow sponsored noopener">Shop {label}</a></p>'
        item_img = f'<figure class="item"><div class="ph"><img src="/images/{p["slug"]}-item-{idx+1}.jpg" alt="{label[0].upper() + label[1:]}" loading="lazy" onerror="this.closest(\'figure\').remove()"></div></figure>'
        blocks.append(f"""<h2>{h}</h2>
{item_img}
<span class="best">Best for</span>
<p><strong>{best}</strong></p>
<p>{text}</p>
{more}
{t}
{pk_html}""")
        if idx == mid - 1 and len(imgs) > 1:
            blocks.append(ph(imgs[1], p["images"][1][0]))
    extra = "".join(p["extra"])
    if p["extra_link"]:
        ek = pick(p['slug'], 'extra')
        if ek:
            extra += prod_card("Our pick", ek[0], "", L(p["slug"], "extra", dp(ek[1])), ek[1])
        else:
            extra += f'<p><a class="btn ghost" href="{L(p["slug"], "extra", amz(p["extra_link"][1]))}" target="_blank" rel="nofollow sponsored noopener">{p["extra_link"][0]}</a></p>'
    body = f"""
<article>
<div class="post-head narrow">
<div class="kicker">{p['kicker']}</div>
<h1>{p['title']}</h1>
<div class="meta">By <a href="/about/#editor">V</a> · {p['date']} · {p['read']}</div>
</div>
<div class="post-hero"><div class="ph"><img src="{imgs[0]}" alt="{p['images'][0][0]}" onerror="this.remove()"></div></div>
<div class="post narrow">
{''.join(f'<p>{x}</p>' for x in p['intro'] + EXP.get(p['slug'], {}).get('intro', []))}
<hr>
{''.join(blocks)}
<hr>
<h2>{p['extra_title']}</h2>
{extra}
{ph(imgs[2], p['images'][2][0]) if len(imgs) > 2 else ''}
<hr>
{extra_sections(p['slug'])}
<hr>
<h2>The bottom line</h2>
<p>{p['outro']}</p>
{('<p>' + EXP[p['slug']]['outro'] + '</p>') if EXP.get(p['slug'], {}).get('outro') else ''}
<p class="disclose">Half Decent Man is reader-supported. As an Amazon Associate, we earn from qualifying purchases at no extra cost to you.</p>
<div class="author-box"><div class="author-mark">V</div><div><span class="best">Written by</span><strong>V, editor of Half Decent Man</strong><p>V spent ten years in fashion buying, sourcing and merchandise planning, including menswear for brands like U.S. Polo Assn. and Flying Machine. She knows what makes something worth the money: fabric, fit, how it's made and what it should cost. <a href="/about/">How we pick products</a></p></div></div>
<!--RELATED-->
</div>
</article>"""
    write(f"posts/{p['slug']}/index.html", page(p["title"], p["desc"], body, url, p["pillar"], imgs[0], p.get("theme", "")))
    all_posts.append((url, p["title"], p["desc"], p["kicker"], imgs[0], [p["pillar"]]))

all_posts.append((POST_URL, POST_TITLE, POST_DESC, "Style · Gift Guides", "/images/grinch-hero.jpg", ["Style", "Hosting"]))

def card(u, t, d, k, img, cls="card"):
    return f"""<a class="{cls}" href="{u}">
<div class="ph"><img src="{img}" alt="" loading="lazy" onerror="this.remove()"></div>
<div class="body"><div class="kicker">{k}</div><h3>{t}</h3><p>{d}</p></div></a>"""

# Featured = the newest post that has its hero photo (so the top of the home page is never a grey box)
_with_photo = [x for x in all_posts if os.path.exists(os.path.join("static", x[4].lstrip("/")))]
feat = _with_photo[0] if _with_photo else all_posts[0]
rest = [x for x in all_posts if x is not feat]
home = f"""
<section class="hero"><div class="wrap">
<div class="kicker">Style · Grooming · Hobbies · Hosting</div>
<h1>Aiming for decent.<br><em>Landing on sharp.</em></h1>
<p>Honest picks and easy upgrades for guys who want to dress better, host better and have a life outside their phone. Mostly.</p>
</div></section>
<div class="wrap">
<h2 class="section-title">Featured</h2>
{card(*feat[:5], cls="card feature")}
<h2 class="section-title">Latest</h2>
<div class="grid">{''.join(card(*x[:5]) for x in rest)}</div>
<h2 class="section-title">Explore</h2>
<div class="pillars">
<a href="/style/"><img src="/images/winter-capsule-wardrobe-men-1.jpg" alt="" loading="lazy" onerror="this.remove()"><span>Style<small>Outfits, fits and gear</small></span></a>
<a href="/grooming/"><img src="/images/five-minute-grooming-routine-1.jpg" alt="" loading="lazy" onerror="this.remove()"><span>Grooming<small>Skin, hair and scent</small></span></a>
<a href="/hobbies/"><img src="/images/offline-hobbies-for-men-1.jpg" alt="" loading="lazy" onerror="this.remove()"><span>Hobbies<small>Offline and worth it</small></span></a>
<a href="/hosting/"><img src="/images/game-night-setup-1.jpg" alt="" loading="lazy" onerror="this.remove()"><span>Hosting<small>Game nights and bar carts</small></span></a>
</div>
</div>
"""
write("index.html", page("Half Decent Man | Style, Grooming, Hobbies and Hosting for Men",
      "Honest picks and easy upgrades for guys who want to dress better, host better and have a life outside their phone.", home, "/"))

pillars = {
    "Style": ("style", "Outfits, fits and gear that make you look like you tried, but not too hard."),
    "Grooming": ("grooming", "Skin, hair, beard and fragrance, kept simple."),
    "Hobbies": ("hobbies", "Offline hobbies worth picking up, and the gear to start."),
    "Hosting": ("hosting", "Game nights, bar carts, watch parties and a place people want to hang out."),
}
for name, (slug, blurb) in pillars.items():
    ps = [x for x in all_posts if name in x[5]]
    inner = f'<div class="grid">{"".join(card(*x[:5]) for x in ps)}</div>' if ps else '<div class="empty">First posts are on the way.</div>'
    body = f"""<div class="wrap page"><div class="kicker">Half Decent Man</div><h1>{name}</h1><p style="color:var(--muted);max-width:560px">{blurb}</p>{inner}</div>"""
    write(f"{slug}/index.html", page(f"{name} | Half Decent Man", blurb, body, f"/{slug}/", name))
about = """<div class="narrow page about"><div class="kicker">About</div><h1>About Half Decent Man</h1>
<p>Half Decent Man is for guys who want to dress a little better, look after themselves, pick up a hobby that doesn't involve a screen, and host friends without panicking. No alpha nonsense, no $900 jackets. Just honest picks and easy upgrades that make a real difference.</p>
<p>We cover four things: <a href="/style/">style</a>, <a href="/grooming/">grooming</a>, <a href="/hobbies/">hobbies</a> and <a href="/hosting/">hosting</a>. Every guide is written to answer one question properly: what should I actually buy or do, and why?</p>
<h2 id="editor">Who writes it</h2>
<div class="author-box"><div class="author-mark">V</div><div><span class="best">Editor</span><strong>V</strong><p>V spent ten years in fashion and retail buying, sourcing and merchandise planning, including menswear for brands like U.S. Polo Assn. and Flying Machine, and later led planning at one of India's biggest e-commerce retailers. That work is mostly about one thing: knowing which products are worth the money and which ones come back as returns. Half Decent Man puts that eye to work on the things guys actually buy, from a winter coat to a bar cart.</p></div></div>
<h2 id="how-we-pick">How we pick products</h2>
<ul>
<li><strong>We start with the job, not the product.</strong> Every guide begins with what you're trying to do: look sharp at a party, fix dry skin, host six people. Then we find the things that do that job well.</li>
<li><strong>We look at what matters.</strong> Materials, fit, build quality, specs, sizing notes, warranty, and what buyers say after weeks of use, especially the complaints.</li>
<li><strong>We favor brands that are easy to buy and easy to return.</strong> Widely available products from established brands, mostly on Amazon with fast shipping.</li>
<li><strong>We give you two options.</strong> A main pick and a second pick that's cheaper, nicer or a better fit for a certain kind of guy.</li>
<li><strong>We say who should skip it.</strong> If a product isn't right for you, the guide says so.</li>
<li><strong>We don't take payment for placement.</strong> No brand can pay to be in a guide. We have not personally tested every product, so we never claim to have; our picks come from research and product know-how.</li>
<li><strong>We update guides.</strong> When a product is discontinued, gets worse or a better option comes out, we change the pick.</li>
</ul>
<h2 id="disclosure">Affiliate disclosure</h2>
<p>Half Decent Man is reader-supported. Some links on this site are affiliate links, including links to Amazon. As an Amazon Associate, we earn from qualifying purchases. If you buy through one of these links, we may earn a small commission at no extra cost to you. It never changes which products we recommend.</p>
<h2 id="contact">Contact</h2>
<p>Questions, corrections or a product we should look at? Email <a href="mailto:creativedigitalstory@gmail.com">creativedigitalstory@gmail.com</a>.</p>
</div>"""
write("about/index.html", page("About | Half Decent Man", "Who writes Half Decent Man, how we pick products, and our affiliate disclosure.", about, "/about/", "About"))
privacy = """<div class="narrow page about"><div class="kicker">Legal</div><h1>Privacy policy</h1>
<p><em>Last updated: December 28, 2026</em></p>
<p>This policy explains what information Half Decent Man (halfdecentman.com) collects when you visit, and how it's used. The short version: we don't ask for your name or email, and we don't sell anything about you.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Google Analytics.</strong> We use Google Analytics to understand how many people visit, which pages they read and roughly where visits come from (for example, Pinterest or Google). Google Analytics uses cookies and collects information such as your device type, browser, approximate location and pages viewed. It does not give us your name. You can learn how Google uses this data at <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">policies.google.com/technologies/partner-sites</a> and opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow">Google Analytics opt-out add-on</a>.</li>
<li><strong>Our own visit counter.</strong> The site keeps simple anonymous counts of page views, finished reads and clicks on product links. These counts are totals only. They don't use cookies and don't identify you.</li>
<li><strong>Hosting logs.</strong> Our host, Cloudflare, processes standard technical information such as your IP address to deliver the site and protect it from abuse.</li>
</ul>
<h2>Amazon and other affiliate links</h2>
<p>When you click a product link, you leave this site and go to Amazon. Amazon may set cookies to know that you came from Half Decent Man, so we can earn a commission if you buy. What Amazon collects is covered by Amazon's own privacy notice. Product images on this site load from Amazon's servers.</p>
<h2>What we don't do</h2>
<ul>
<li>We don't sell or rent your personal information.</li>
<li>We don't run third-party ad networks on this site.</li>
<li>We don't knowingly collect information from children under 13.</li>
</ul>
<h2>Your choices</h2>
<p>You can block or delete cookies in your browser settings, use private browsing, or install the Google Analytics opt-out add-on. The site works the same without cookies.</p>
<h2>Changes</h2>
<p>If this policy changes, we'll update the date at the top of this page.</p>
<h2>Contact</h2>
<p>Questions about privacy? Email <a href="mailto:creativedigitalstory@gmail.com">creativedigitalstory@gmail.com</a>.</p>
</div>"""
write("privacy/index.html", page("Privacy policy | Half Decent Man", "How Half Decent Man handles analytics, cookies and affiliate links.", privacy, "/privacy/"))

# Related posts at the end of every post: same section first, then newest, three in all
def related_for(u, pillars_of):
    same = [x for x in all_posts if x[0] != u and set(x[5]) & set(pillars_of)]
    others = [x for x in all_posts if x[0] != u and x not in same]
    pick = (same + others)[:3]
    cards = "".join(card(*x[:5]) for x in pick)
    return f'<section class="related"><h2>Keep reading</h2><div class="grid">{cards}</div></section>'
for x in all_posts:
    fp = os.path.join(ROOT, x[0].strip("/"), "index.html")
    html = open(fp).read()
    open(fp, "w").write(html.replace("<!--RELATED-->", related_for(x[0], x[5])))

write("404.html", page("Page not found | Half Decent Man", "Page not found.",
      '<div class="narrow page" style="text-align:center"><h1>Well, that\'s not decent.</h1><p>This page doesn\'t exist.</p><a class="btn" href="/">Back home</a></div>', "/404.html"))

write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#141210"/><text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#c8a26a" font-style="italic">hd</text></svg>')
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/"] + [x[0] for x in all_posts] + ["/style/", "/grooming/", "/hobbies/", "/hosting/", "/about/", "/privacy/"]
IMGNAMES = ["grinch-hero.jpg","grinch-flatlay.jpg","grinch-watch-party.jpg","grinch-snacks.jpg"] + [f"{p['slug']}-{i+1}.jpg" for p in POSTS for i in range(len(p['images']))]
today = datetime.date.today().isoformat()
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("images/_README.txt", "Put the ChatGPT blog photos here as JPGs with these exact names:\n" + "\n".join(" " + n for n in IMGNAMES) + "\nUntil then the site shows a dark green and red block in their place.\n")
print("built")
