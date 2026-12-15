"""Build the neighborhood ("areas we serve") pages from the airport page's layout.

Run: python3 tools/areas.py   (then python3 tools/blog.py to refresh the sitemap)
Edit the PAGES list below to change wording; every page is rebuilt from it.
"""
import re, json, os, html
D = 'https://littleitalysmokevape.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
tpl = open('24-hour-smoke-shop-near-airport/index.html').read()

VAPES = 'Geekvape, Vaporesso, SMOK, Uwell, Voopoo, Lost Vape and Aspire'
CIGARS = 'Cohiba, Montecristo, Romeo y Julieta, Oliva, My Father, Rocky Patel and more'
CIGS = 'Marlboro, Parliament, American Spirit and Capri'
PAPERS = 'Raw, OCB, Elements and Zig-Zag'
DELIVERY_Q = ('Do you deliver?',
              'Snacks, drinks and everyday essentials are on DoorDash and Uber Eats, so check either app for what can be delivered to your address. '
              'Tobacco and vape products always require a valid ID showing you are 21 or older.')

PAGES = [
 dict(
  slug='mushroom-chocolates',
  crumb='Mushroom chocolates',
  title='Mushroom Chocolates in San Diego | Open 24/7 in Little Italy',
  desc='Rize mushroom chocolate bars in 12 g and 5 g sizes and eight flavors at Little Italy Smoke & Vape, San Diego. Open 24 hours, minutes from downtown.',
  h1='Mushroom chocolates in San Diego',
  big='Mushroom<br>chocolates.<br><span class="accent">Open 24/7.</span>',
  lede='Little Italy Smoke &amp; Vape has a full shelf of Rize mushroom chocolate bars, and we never close. Walk in any hour at 1835 Columbia St, minutes from downtown, the Gaslamp and East Village.',
  img='shop-interior', img_alt='Inside Little Italy Smoke &amp; Vape, where mushroom chocolates and gummies are sold 24 hours a day in San Diego',
  about_h='What’s on<br>the shelf.',
  photo=('mushroom-chocolate-shelf','Rize mushroom chocolate bars in 12 g and 5 g sizes on the shelf at Little Italy Smoke &amp; Vape in San Diego', 1200, 564),
  about=[
   'This is our Rize chocolate shelf, photographed in the shop. Every product is packaged and labeled by its brand, so you can read the ingredients and serving information before you buy.',
   '<strong>Rize mushroom chocolate bars</strong> come in two sizes, a 12 g bar and a smaller 5 g bar. Flavors on the shelf include Shortcake Dream, Caramel Crunch, Peanut Butter Crunch, Puffed Crunch, Nutty Crunch, Pebble Crunch, Dark Crunch and Matcha. Rize mushroom gummies are next to the bars.',
   'The <strong>12 g Rize bars</strong> are the bigger bars on the top shelf, in Shortcake Dream, Caramel Crunch and Peanut Butter Crunch. The <strong>5 g Rize bars</strong> are smaller bars in a wider spread of flavors, from Matcha and Nutty Crunch to Pebble Crunch and Dark Crunch, if you want to try more than one.',
   'Prefer gummies? See our <a href="/mushroom-gummies/">mushroom gummies</a> from Road Trip and Rize. Stock changes as new flavors and sizes come in. Looking for something specific? Call <a href="tel:+16192126849">(619) 212-6849</a> and we’ll tell you what’s on the shelf right now. Most shops downtown close by midnight. We’re open 24 hours a day, 7 days a week.',
  ],
  cards_h='Pick your<br>format.',
  cards=[
   ('Rize 12 g bars', 'Bigger<br>bars', 'Shortcake Dream, Caramel Crunch and Peanut Butter Crunch.', 'tel:+16192126849'),
   ('Rize 5 g bars', 'Smaller<br>bars', 'Puffed Crunch, Nutty Crunch, Pebble Crunch, Dark Crunch, Matcha and more.', 'tel:+16192126849'),
   ('Gummies', 'Mushroom<br>gummies', 'Road Trip and Rize mushroom gummies. See the full gummy lineup.', '/mushroom-gummies/'),
   ('Market', 'Drinks<br>&amp; snacks', 'Cold drinks, iced coffee, chips and international candy, any hour.', '/market/'),
  ],
  near_h='Close to<br>downtown.',
  near_p='Rough drive or rideshare times to 1835 Columbia St with light late-night traffic.',
  near=[('Little Italy','~2 min'),('Gaslamp Quarter','~7 min'),('East Village','~8 min'),('Bankers Hill','~5 min'),('Golden Hill','~10 min')],
  faq=[
   ('Where can I buy mushroom chocolates in San Diego?', 'Little Italy Smoke &amp; Vape at 1835 Columbia St carries Rize mushroom chocolate bars, plus Road Trip and Rize mushroom gummies, and we’re open 24 hours a day, 7 days a week.'),
   ('Is there a store open late or 24 hours that sells mushroom chocolates?', 'Yes. We never close, so you can walk in at any hour, minutes from downtown, the Gaslamp and East Village.'),
   ('What mushroom chocolate brands and flavors do you carry?', 'Rize bars in Shortcake Dream, Caramel Crunch, Peanut Butter Crunch, Puffed Crunch, Nutty Crunch, Pebble Crunch, Dark Crunch and Matcha. Stock changes, so call (619) 212-6849 to check.'),
   ('Do you carry Rize mushroom chocolate?', 'Yes. We stock Rize mushroom chocolate bars in both the 12 g and 5 g sizes. Flavors change as new stock comes in, so call (619) 212-6849 to check today’s lineup.'),
   ('Do you sell mushroom gummies too?', 'Yes. We carry Road Trip and Rize mushroom gummies. See our <a href="/mushroom-gummies/">mushroom gummies page</a> for flavors.'),
   ('Do I need to order ahead?', 'No. Just walk in. If you want a specific product, call first and we’ll check it’s in stock.'),
  ],
 ),
 dict(
  slug='mushroom-gummies',
  crumb='Mushroom gummies',
  title='Road Trip Mushroom Gummies in San Diego | Open 24/7',
  desc='Road Trip mushroom gummies, plus Rize, at Little Italy Smoke & Vape in San Diego. Open 24 hours, minutes from downtown, the Gaslamp and East Village.',
  h1='Road Trip mushroom gummies &amp; more in San Diego',
  big='Road Trip<br>gummies.<br><span class="accent">Any hour.</span>',
  lede='Looking for Road Trip mushroom gummies in San Diego? We carry them, plus Rize mushroom gummies, and we never close. Walk in any hour at 1835 Columbia St, minutes from downtown, the Gaslamp and East Village.',
  img='shop-interior', img_alt='Inside Little Italy Smoke &amp; Vape, where mushroom gummies are sold 24 hours a day in San Diego',
  about_h='The gummy<br>shelf.',
  about=[
   '<strong>Road Trip mushroom gummies</strong> are one of the best-known names in mushroom gummies, and one of the brands people ask us for most. They come in sealed, labeled pouches, and flavors rotate as new stock comes in, so ask at the counter which ones are in today.',
   '<strong>Rize mushroom gummies</strong> come from the same brand as the Rize chocolate bars on our shelf, and they sit right next to them. If you’d rather have chocolate, see our <a href="/mushroom-chocolates/">mushroom chocolates</a>, with Rize bars in 12 g and 5 g sizes.',
   'Every gummy we carry is packaged and labeled by its brand, so you can read the ingredients and serving information on the pouch before you buy.',
   'Looking for a specific brand or flavor? Call <a href="tel:+16192126849">(619) 212-6849</a> and we’ll check the shelf for you before you make the trip. Most shops downtown close by midnight. We’re open 24 hours a day, 7 days a week.',
  ],
  cards_h='Pick your<br>brand.',
  cards=[
   ('Road Trip', 'Road Trip<br>gummies', 'Road Trip mushroom gummies in sealed pouches. Flavors rotate, so call or ask at the counter.', 'tel:+16192126849'),
   ('Rize', 'Rize<br>gummies', 'Rize mushroom gummies, from the same brand as our Rize chocolate bars.', 'tel:+16192126849'),
   ('Chocolate', 'Mushroom<br>chocolates', 'Rather have chocolate? Rize bars in 12 g and 5 g sizes and a dozen flavors.', '/mushroom-chocolates/'),
   ('Market', 'Drinks<br>&amp; snacks', 'Cold drinks, iced coffee, chips and international candy, any hour.', '/market/'),
  ],
  near_h='Close to<br>downtown.',
  near_p='Rough drive or rideshare times to 1835 Columbia St with light late-night traffic.',
  near=[('Little Italy','~2 min'),('Gaslamp Quarter','~7 min'),('East Village','~8 min'),('Bankers Hill','~5 min'),('Golden Hill','~10 min')],
  faq=[
   ('Where can I buy Road Trip gummies in San Diego?', 'Little Italy Smoke &amp; Vape at 1835 Columbia St carries Road Trip mushroom gummies, and we’re open 24 hours a day, 7 days a week. Flavors rotate, so call (619) 212-6849 to check what’s in.'),
   ('Where can I buy mushroom gummies in San Diego?', 'Little Italy Smoke &amp; Vape at 1835 Columbia St carries Road Trip and Rize mushroom gummies, and we’re open 24 hours a day, 7 days a week.'),
   ('Is there a store open 24 hours that sells mushroom gummies?', 'Yes. We never close, so you can walk in at any hour, minutes from downtown, the Gaslamp and East Village.'),
   ('Do you have Rize gummies?', 'Yes. Rize mushroom gummies are next to the Rize chocolate bars. Call to check flavors.'),
   ('Do I need to order ahead?', 'No. Just walk in. If you want a specific brand or flavor, call first and we’ll check it’s in stock.'),
  ],
 ),
 dict(
  slug='east-village-gaslamp-smoke-shop',
  crumb='East Village & Gaslamp',
  title='24-Hour Smoke Shop Near East Village & Gaslamp, San Diego',
  desc='Open 24/7 about a mile from East Village, the Gaslamp, Petco Park and the Marina. Vapes, cigars, cigarettes, papers, hookah, snacks and drinks.',
  h1='24-hour smoke shop &amp; vape near East Village, the Gaslamp &amp; the Marina',
  big='Out late<br>downtown?<br><span class="accent">We’re open.</span>',
  lede='After the Gaslamp bars let out and most of downtown has closed, Little Italy Smoke &amp; Vape is still open. We’re about a mile from East Village, the Gaslamp Quarter, Petco Park and Seaport Village, with vapes, cigars, cigarettes, papers, hookah, cold drinks and snacks, 24 hours a day at 1835 Columbia St.',
  img='storefront-night', img_alt='Little Italy Smoke &amp; Vape lit up at night on Columbia Street, a short ride from East Village and the Gaslamp Quarter',
  cards_h='One stop,<br>any hour.',
  cards=[
   ('Vapes', 'Devices,<br>pods &amp; coils', f'{VAPES} devices, pods and coils, plus batteries and chargers for a dead device after a game or a night out.', '/vape-shop/'),
   ('Cigars &amp; cigarettes', 'Humidor &amp;<br>counter', f'Premium cigars from {CIGARS} in our humidor, and {CIGS} cigarettes behind the counter.', '/glass-hookah-cigars/'),
   ('Papers &amp; glass', 'Papers, glass<br>&amp; hookah', f'{PAPERS} papers and cones, lighters, grinders, a full glass wall and hookah supplies.', '/glass-hookah-cigars/'),
   ('Market', 'Drinks<br>&amp; snacks', 'Cold drinks, energy drinks, iced coffee, chips, international candy and late-night essentials.', '/market/'),
  ],
  near_h='How close<br>we are.',
  near_p='Times are rough drive or rideshare estimates from each spot to 1835 Columbia St with light late-night traffic.',
  near=[('Gaslamp Quarter','~7 min'),('East Village','~8 min'),('Petco Park','~8 min'),('Convention Center','~8 min'),('Seaport Village &amp; Marina','~6 min')],
  faq=[
   ('Is there a 24-hour smoke shop near the Gaslamp Quarter?', 'Yes. Little Italy Smoke &amp; Vape at 1835 Columbia St is open 24 hours a day, 7 days a week, about a mile from the Gaslamp Quarter.'),
   ('Is there a vape shop open late near East Village?', f'Yes. We never close, and we carry {VAPES} devices, pods and coils, plus batteries and chargers. 21+ with valid ID.'),
   ('How far are you from Petco Park?', 'About a mile northwest, a few minutes by car or rideshare. Set your map to 1835 Columbia St, San Diego, CA 92101.'),
   DELIVERY_Q,
  ],
 ),
 dict(
  slug='golden-hill-smoke-shop',
  crumb='Golden Hill & Sherman Heights',
  title='24-Hour Smoke Shop Near Golden Hill & Sherman Heights, San Diego',
  desc='Need a smoke shop at 2 a.m. in Golden Hill, Sherman Heights, South Park or on Imperial Ave? We’re open 24/7, about two miles west at 1835 Columbia St.',
  h1='24-hour smoke shop &amp; vape for Golden Hill, Sherman Heights, South Park &amp; Imperial Ave',
  big='Everything<br>else closed?<br><span class="accent">We’re not.</span>',
  lede='Little Italy Smoke &amp; Vape never closes. If you’re in Golden Hill, Sherman Heights, South Park, Barrio Logan or along Imperial Ave and need vapes, cigarettes, papers, a cold drink or a snack in the middle of the night, we’re about two miles west, open 24 hours a day at 1835 Columbia St.',
  img='shop-interior', img_alt='Inside Little Italy Smoke &amp; Vape, the 24-hour smoke shop for Golden Hill and Sherman Heights, with glass, papers and accessories',
  cards_h='Worth the<br>short drive.',
  cards=[
   ('Open 24/7', 'Any hour,<br>every day', 'Early shift, late shift or just up late: the doors are open every hour of every day, holidays included.', '/#visit'),
   ('Vapes', 'Devices,<br>pods &amp; coils', f'{VAPES} devices, pods and coils, plus the batteries and chargers that always seem to die at night.', '/vape-shop/'),
   ('Tobacco', 'Cigarettes<br>&amp; cigars', f'{CIGS} cigarettes, and premium cigars from {CIGARS} in our humidor.', '/glass-hookah-cigars/'),
   ('Market', 'Drinks, snacks<br>&amp; essentials', f'{PAPERS} papers, lighters, cold drinks, snacks, international candy and the everyday things you ran out of.', '/market/'),
  ],
  near_h='How close<br>we are.',
  near_p='Times are rough drive or rideshare estimates to 1835 Columbia St with light late-night traffic. Head west into downtown on Broadway or Market St, then north to Little Italy.',
  near=[('Golden Hill','~10 min'),('Sherman Heights','~10 min'),('Imperial Ave','~9 min'),('Barrio Logan','~10 min'),('South Park','~12 min')],
  faq=[
   ('Is there a 24-hour smoke shop near Golden Hill?', 'Yes. Little Italy Smoke &amp; Vape is open 24 hours a day, 7 days a week at 1835 Columbia St, about two miles west of Golden Hill.'),
   ('Is there a smoke shop open late near Imperial Ave or Sherman Heights?', 'Yes. We never close, so it doesn’t matter how late it is. We’re about a 10-minute drive from Imperial Ave and Sherman Heights.'),
   ('How do I get there from Golden Hill?', 'Head west into downtown on Broadway or Market St, then north to Columbia St in Little Italy. Set your map to 1835 Columbia St, San Diego, CA 92101.'),
   DELIVERY_Q,
  ],
 ),
 dict(
  slug='hillcrest-bankers-hill-smoke-shop',
  crumb='Hillcrest, Bankers Hill & Mission Hills',
  title='24-Hour Smoke Shop Near Hillcrest, Bankers Hill & Mission Hills',
  desc='Open 24/7 just down the hill from Hillcrest, Bankers Hill and Mission Hills: vapes, cigars, cigarettes, papers, hookah, snacks and drinks at 1835 Columbia St.',
  h1='24-hour smoke shop &amp; vape near Hillcrest, Bankers Hill &amp; Mission Hills',
  big='Late night<br>uptown?<br><span class="accent">Come down<br>the hill.</span>',
  lede='Little Italy Smoke &amp; Vape is just down the hill from Bankers Hill, Hillcrest and Mission Hills, and we’re open 24 hours a day. Vapes, cigars, cigarettes, papers, glass, hookah, cold drinks and snacks at 1835 Columbia St in Little Italy.',
  img='candy-wall', img_alt='International candy wall at the 24-hour market at Little Italy Smoke &amp; Vape, near Hillcrest and Bankers Hill',
  cards_h='All in<br>one stop.',
  cards=[
   ('Vapes', 'Devices,<br>pods &amp; coils', f'{VAPES} devices, pods and coils. Not sure what fits your device? Ask at the counter.', '/vape-shop/'),
   ('Cigars &amp; hookah', 'Humidor<br>&amp; hookah', f'Premium cigars from {CIGARS}, plus hookahs, hoses, coals and hookah tobacco.', '/glass-hookah-cigars/'),
   ('Papers &amp; glass', 'Papers<br>&amp; glass', f'{PAPERS} papers and cones, grinders, lighters and a full glass wall. {CIGS} cigarettes too.', '/glass-hookah-cigars/'),
   ('Market', 'Snacks<br>&amp; drinks', 'International candy, chips, cold drinks, iced coffee and groceries, any hour.', '/market/'),
  ],
  near_h='How close<br>we are.',
  near_p='Times are rough drive or rideshare estimates to 1835 Columbia St with light late-night traffic. Head south toward Little Italy on India St or Fourth Ave.',
  near=[('Bankers Hill','~5 min'),('Mission Hills','~7 min'),('Hillcrest','~8 min'),('Balboa Park','~7 min'),('Middletown','~3 min')],
  faq=[
   ('Is there a 24-hour smoke shop near Hillcrest?', 'Yes. Little Italy Smoke &amp; Vape at 1835 Columbia St is open 24 hours a day, 7 days a week, about an 8-minute drive from Hillcrest.'),
   ('Is there a vape shop open late near Bankers Hill or Mission Hills?', f'Yes. We never close, and we carry {VAPES} devices, pods and coils. 21+ with valid ID.'),
   ('How do I get there from Hillcrest?', 'Head south toward Little Italy on India St or Fourth Ave, then to Columbia St. Set your map to 1835 Columbia St, San Diego, CA 92101.'),
   DELIVERY_Q,
  ],
 ),
]

def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('  ', ' ').strip()

def build(p):
    url = f'{D}/{p["slug"]}/'
    s = tpl
    head_old = re.search(r'<title>.*?<script type="application/ld\+json">', s, re.S).group(0)
    t, d = p['title'], p['desc']
    head = (f'<title>{t.replace("&","&amp;")}</title>\n'
            f'<meta name="description" content="{d.replace("&","&amp;")}">\n'
            f'<link rel="canonical" href="{url}">\n<meta name="theme-color" content="#0F0E0C">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Little Italy Smoke &amp; Vape">\n'
            f'<meta property="og:title" content="{t.replace("&","&amp;")}">\n<meta property="og:description" content="{d.replace("&","&amp;")}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{D}/images/share.jpg">\n')
    rest = head_old[head_old.index('<link rel="icon"'):]
    s = s.replace(head_old, head + rest)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url, "url": url, "name": t, "description": d,
         "about": {"@id": f"{D}/#store"}, "isPartOf": {"@id": f"{D}/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{D}/"},
            {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in p['faq']]}]}
    s = re.sub(r'(<script type="application/ld\+json">).*?(</script>)',
               lambda m: m.group(1) + '\n' + json.dumps(ld, indent=1, ensure_ascii=False) + '\n' + m.group(2), s, count=1, flags=re.S)
    main = f'''<main>
<div class="wrap hero">
<div class="hero-text">
<h1 class="mono muted">{p['h1']}</h1>
<p class="disp" style="font-size:clamp(64px,9vw,136px)" aria-hidden="true">{p['big']}</p>
<div>
<p class="lede">{p['lede']}</p>
<div class="row">
<a class="btn btn-light" href="https://www.google.com/maps/search/?api=1&amp;query=Little+Italy+Smoke+%26+Vape&amp;query_place_id=ChIJuR_7BgtV2YARfAlazUh6-Gw">Get directions</a>
<a class="btn btn-line" href="tel:+16192126849">Call the shop</a>
</div>
</div>
</div>
<img src="/images/{p['img']}.webp" alt="{p['img_alt']}" width="900" height="1200" fetchpriority="high" style="flex:1 1 420px;min-width:0;width:100%;height:auto;min-height:520px;max-height:720px;align-self:stretch;object-fit:cover;object-position:30% 55%;border:1px solid #2A2824">
</div>

''' + (('<section aria-labelledby="about" style="padding-bottom:0"><div class="wrap"><div style="max-width:900px"><h2 id="about" class="disp h2" style="margin-bottom:24px">' + p['about_h'] + '</h2>' + (f'<img src="/images/{p["photo"][0]}.webp" alt="{p["photo"][1]}" width="{p["photo"][2]}" height="{p["photo"][3]}" loading="lazy" style="width:100%;height:auto;border:1px solid #2A2824;margin:8px 0 24px">' if p.get('photo') else '') + ''.join(f'<p style="font-size:19px;line-height:1.65;color:#E4DFD5">{x}</p>' for x in p['about']) + '</div></div></section>\n') if p.get('about') else '') + f'''<section aria-labelledby="what">
<div class="wrap">
<div class="split"><h2 id="what" class="disp h2">{p['cards_h']}</h2>
<p class="muted" style="margin:0;max-width:400px">At 1835 Columbia St in Little Italy, open 24 hours a day, 7 days a week. Tobacco and vape sales 21+ with valid ID.</p></div>
<div class="cards">
''' + '\n'.join(
        f'<article class="card {"c-dark" if i % 2 == 0 else "c-light"}"><p class="mono {"accent" if i % 2 == 0 else ""}" style="font-size:12px{"" if i % 2 == 0 else ";color:#6B665C"}">{lab}</p><h3 class="disp">{h}</h3><p>{body}</p><p><a href="{href}" style="color:inherit">{"Call to check stock" if href.startswith("tel:") else "See more"}</a></p></article>'
        for i, (lab, h, body, href) in enumerate(p['cards'])) + f'''
</div>
</div>
</section>

<section class="near" aria-labelledby="near">
<div class="wrap">
<div style="flex:1 1 420px">
<h2 id="near" class="disp h2">{p['near_h']}</h2>
<p style="max-width:420px;margin-top:24px">{p['near_p']}</p>
</div>
<ul>
''' + '\n'.join(f'<li><span class="disp">{n}</span><span class="mono">{m}</span></li>' for n, m in p['near']) + f'''
</ul>
</div>
</section>

<section id="faq" class="faq" aria-labelledby="faqh">
<div class="wrap">
<h2 id="faqh" class="disp h2" style="flex:1 1 340px">Good<br>questions.</h2>
<dl>
''' + '\n'.join(f'<dt>{q}</dt>\n<dd>{a}</dd>' for q, a in p['faq']) + '\n</dl>\n</div>\n</section>\n'
    visit = re.search(r'<section id="visit".*?</section>', tpl, re.S).group(0)
    s = re.sub(r'<main>.*?</main>', lambda m: main + '\n' + visit + '\n</main>', s, count=1, flags=re.S)
    os.makedirs(p['slug'], exist_ok=True)
    open(f'{p["slug"]}/index.html', 'w').write(s)
    return p['slug']

if __name__ == '__main__':
    for p in PAGES:
        print('built', build(p), len(p['title']), len(p['desc']))
