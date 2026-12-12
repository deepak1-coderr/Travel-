"""Generates ../site/index.html from the data below. Edit the data, then run: python3 build.py"""
import json, html, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
SITE = "https://triviadigitalscoop.com"
PHONE, TEL = "+977 980-2059352", "+9779802059352"
EMAIL = "triviadigitalscoop@gmail.com"
ADDRESS = "Pani Tanking, Birgunj 44300, Nepal"
WA = "https://wa.me/9779802059352"
INSTA = "https://www.instagram.com/trivia.digital_scoop"
FB = "https://www.facebook.com/triviadigitalscoop"
MAP_Q = "Trivia+Digital+Scoop,+Pani+Tanki,+Birgunj+44300,+Nepal"

def icon(name, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

ICONS = {
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 10.5l6.8-4M8.6 13.5l6.8 4"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.5-4.5M8 12l2-2 2 1.5 2.5-3"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',
 "funnel": '<path d="M3 4h18l-7 8v6l-4 2v-8z"/>',
 "pen": '<path d="M12 19l7-7 3 3-7 7zM18 13l-1.500-7.500L2 2l3.500 14.500L13 18zM2 2l7.600 7.600"/><circle cx="11" cy="11" r="2"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
 "image": '<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.500" cy="8.500" r="1.500"/><path d="M21 15l-5-5L5 21"/>',
 "code": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="M9 9l-3 3 3 3M15 9l3 3-3 3"/>',
 "doc": '<path d="M14 3H6a2 2 0 00-2 2v14a2 2 0 002 2h12a2 2 0 002-2V9zM14 3v6h6M8 13h8M8 17h5"/>',
 "bulb": '<path d="M9 18h6M10 22h4M12 2a7 7 0 00-4 12.700c.6.5 1 1.3 1 2.3h6c0-1 .4-1.800 1-2.300A7 7 0 0012 2z"/>',
 "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
 "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0114 0M16 4a4 4 0 010 8M18 14a7 7 0 014 7"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
 "chat": '<path d="M21 12a8 8 0 01-11.600 7.100L4 21l1.900-5.400A8 8 0 1121 12z"/>',
 "phone": '<path d="M22 16.900v3a2 2 0 01-2.200 2A19.800 19.800 0 012.100 4.200 2 2 0 014.100 2h3a2 2 0 012 1.700c.1 1 .4 2 .7 2.800a2 2 0 01-.5 2.100L8.100 9.900a16 16 0 006 6l1.300-1.300a2 2 0 012.100-.4c.9.3 1.800.6 2.800.7a2 2 0 011.700 2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "insta": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.500" cy="6.500" r=".6"/>',
 "fb": '<path d="M15 3h-2a4 4 0 00-4 4v3H6v4h3v7h4v-7h3l1-4h-4V7.500c0-.6.4-1 1-1h2z"/>',
}
SPRITE = '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>'
    for k, v in ICONS.items()) + "</svg>"

# (slug, icon, title, heading, description, benefits, button)
SERVICES = [
 ("digital-marketing","target","Digital Marketing","One plan across every channel",
  "We bring search, social, content and ads together so your marketing pulls in one direction.",
  ["A clear strategy built around your goals","Consistent message on every platform","Budget spent where your customers are"],"Plan my marketing"),
 ("social-media-marketing","share","Social Media Marketing","Turn followers into customers",
  "We plan, publish and promote content on Facebook, Instagram and TikTok that keeps your brand in people's minds.",
  ["A planned content calendar","Audience-targeted promotions","Regular engagement with your community"],"Grow my social media"),
 ("seo","search","Search Engine Optimization (SEO)","Be found when people search",
  "We improve your website's structure, content and speed so search engines understand it and customers can find it.",
  ["Keyword research for your market","On-page and technical fixes","Visibility that builds over time"],"Improve my ranking"),
 ("local-seo","pin","Local SEO &amp; Google Business Profile","Stand out on Google Maps",
  "We set up and optimise your Google Business Profile so nearby customers in Birgunj and beyond can find, call and visit you.",
  ["Accurate business details and categories","Photos, posts and review guidance","More ways for locals to reach you"],"Get me on the map"),
 ("lead-generation","funnel","Lead Generation","Bring in real enquiries",
  "We build campaigns and landing pages designed to collect contacts from people interested in what you sell.",
  ["Targeting matched to your buyer","Simple forms and WhatsApp journeys","Enquiries you can follow up directly"],"Get more leads"),
 ("graphic-designing","pen","Graphic Designing","Design that stops the scroll",
  "Banners, flyers, posters and marketing creatives made to look sharp on screen and in print.",
  ["On-brand, consistent visuals","Files ready for print and digital","Clear layouts that get the message across"],"Order a design"),
 ("brand-identity","layers","Brand Identity Design","A brand people remember",
  "Logo, colours, typography and guidelines that give your business one recognisable face.",
  ["A distinctive logo system","Defined colours and fonts","Consistency from signboard to profile picture"],"Build my brand"),
 ("social-post-design","image","Social Media Post Designing","Posts worth stopping for",
  "Ready-to-publish post, story and campaign designs, including festival greetings and offer announcements.",
  ["Sized correctly for each platform","Festival and offer creatives","A feed that looks put together"],"Design my posts"),
 ("web-development","code","Website Design &amp; Development","A website that works for you",
  "Fast, mobile-friendly websites that explain what you do and make it easy for visitors to get in touch.",
  ["Designed for phones first","Search-friendly structure","Call, WhatsApp and enquiry buttons built in"],"Start my website"),
 ("content-marketing","doc","Content Marketing","Say something useful",
  "Articles, captions and video ideas that answer your customers' questions and earn their trust.",
  ["Content planned around your audience","Supports your SEO and social media","A consistent brand voice"],"Plan my content"),
]

WHY = [("bulb","Creative Solutions","Ideas shaped to your business, not recycled from someone else's."),
 ("sliders","Customized Strategies","Your market, budget and goals decide the plan."),
 ("pen","Professional Design","Clean, consistent visuals that make your business look its best."),
 ("users","Customer-Focused Approach","We listen first, and keep you informed as the work moves."),
 ("trend","Growth-Oriented Thinking","Every activity is tied back to enquiries, visibility or sales."),
 ("chat","Dedicated Support","Reach us by phone or WhatsApp during business hours.")]

STEPS = [("Understand Your Business","We learn what you sell, who buys it and where you want to be."),
 ("Build a Strategy","We choose the channels, content and priorities that fit your goals."),
 ("Execute Creative Solutions","We design, write, build and publish, with your approval along the way."),
 ("Optimize &amp; Grow","We review what is working, adjust the plan and build on it.")]

# Portfolio: original concept pieces, NOT client work. Replace art with real images when available.
WORK = [
 ("graphic","Graphic Design","Festival offer poster","a1",
  '<span class="k">Festive Season</span><b>Big<br>Dashain<br>Offer</b><span class="pill">Visit our store</span><i class="kite"></i>'),
 ("social","Social Media Campaigns","Café launch campaign","a2",
  '<div class="phone"><span class="dot"></span><div class="shot"><b>Now<br>brewing.</b><i class="cup"></i></div><span class="ln"></span><span class="ln s"></span></div>'),
 ("branding","Branding","Home décor identity","a3",
  '<div class="mono">n<em>.</em></div><b class="word">nivaas</b><div class="sw"><i></i><i></i><i></i><i></i></div>'),
 ("creative","Marketing Creatives","Fitness studio banner","a4",
  '<span class="k">New batch open</span><b>Stronger<br>every day</b><span class="pill">Join now</span><i class="ring"></i>'),
 ("social","Social Media Campaigns","Clothing store carousel","a5",
  '<div class="cards"><i></i><i></i><i></i></div><b>New arrivals</b>'),
 ("branding","Branding","Bakery packaging","a6",
  '<div class="bag"><span>FRESH DAILY</span><b>Crumb<br>&amp; Co.</b></div>'),
]

NAV = [("home","Home"),("about","About Us"),("services","Services"),("work","Our Work"),("contact","Contact")]

FAQ = [("What services does Trivia Digital Scoop offer?","Digital marketing, social media marketing, SEO, local SEO, lead generation, graphic and brand design, social post design, website development and content marketing."),
 ("Where is your office?","We are at Pani Tanking, Birgunj 44300, Nepal."),
 ("Do you work with businesses outside Birgunj?","Get in touch and tell us where you are. Much of digital marketing and design work can be planned and delivered online."),
 ("How do I get a quote?","Send the form below, call or WhatsApp +977 980-2059352 with a short note about your business and what you need."),]

logo = '<a class="logo" href="#home" aria-label="Trivia Digital Scoop, home"><svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" class="lg-bg"/><path d="M10 12h16v5h-5.5v13h-5V17H10z" fill="#fff"/><circle cx="29.5" cy="27.5" r="3.5" fill="#ff5a36"/></svg><span><strong>Trivia</strong><small>Digital Scoop</small></span></a>'

def service_card(n, s):
    slug, ic, title, head, desc, bens, cta = s
    lis = "".join(f"<li>{icon('check')}{b}</li>" for b in bens)
    return f'''<article class="svc reveal" id="{slug}">
<div class="svc-top"><span class="ico">{icon(ic)}</span><span class="num">{n:02d}</span></div>
<h3>{title}</h3><p class="lead">{head}</p><p>{desc}</p>
<ul>{lis}</ul>
<a class="link" href="#contact" data-service="{title}">{cta}{icon('arrow')}</a></article>'''

schema = {"@context":"https://schema.org","@graph":[
 {"@type":"ProfessionalService","@id":SITE+"/#org","name":"Trivia Digital Scoop Pvt. Ltd.","url":SITE+"/","image":SITE+"/assets/og.png",
  "description":"We specialize in crafting innovative and effective digital marketing strategies tailored to meet the unique needs of our clients.",
  "telephone":TEL,"email":EMAIL,"address":{"@type":"PostalAddress","streetAddress":"Pani Tanking","addressLocality":"Birgunj","postalCode":"44300","addressCountry":"NP"},
  "areaServed":["Birgunj","Nepal"],"sameAs":[INSTA,FB],
  "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":html.unescape(s[2])}} for s in SERVICES]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]}

TITLE = "Digital Marketing Agency in Birgunj, Nepal | Trivia Digital Scoop"
DESC = "Trivia Digital Scoop is a digital marketing agency in Birgunj offering SEO, social media marketing, graphic design, lead generation and website design in Nepal."

nav_links = "".join(f'<a href="#{i}">{t}</a>' for i,t in NAV)
options = "".join(f"<option>{s[2]}</option>" for s in SERVICES) + "<option>Not sure yet</option>"
filters = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k=="all" else "false"}">{t}</button>' for k,t in
  [("all","All"),("graphic","Graphic Design"),("social","Social Media Campaigns"),("branding","Branding"),("creative","Marketing Creatives")])

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{SITE}/">
<meta name="theme-color" content="#0b1533">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Trivia Digital Scoop">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/sora.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add("js")</script>
<script type="application/ld+json">{json.dumps(schema)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
<header class="nav" id="nav">
<div class="wrap nav-in">
{logo}
<nav id="menu" aria-label="Main">{nav_links}<a class="btn btn-accent" href="#contact">Get a Free Consultation</a></nav>
<button class="burger" type="button" aria-controls="menu" aria-expanded="false" aria-label="Open menu"><span></span><span></span><span></span></button>
</div>
</header>
<main id="main">

<section class="hero" id="home">
<div class="wrap hero-in">
<div class="hero-copy">
<p class="eyebrow">Digital marketing agency in Birgunj</p>
<h1>Grow your business.<br>Dominate your <span class="hl">digital presence.</span></h1>
<p class="sub">We help ambitious businesses grow through powerful digital marketing, creative design, strategic SEO, and quality lead generation.</p>
<div class="actions"><a class="btn btn-accent btn-lg" href="#contact">Get Started{icon('arrow')}</a><a class="btn btn-ghost btn-lg" href="#services">Explore Our Services</a></div>
<p class="hero-note">{icon('chat')}Prefer to chat? <a href="{WA}" target="_blank" rel="noopener">Message us on WhatsApp</a></p>
</div>
<div class="stage" aria-hidden="true">
<div class="orbit o1"></div><div class="orbit o2"></div>
<div class="panel">
<div class="panel-bar"><i></i><i></i><i></i></div>
<div class="chips"><span class="on">Search</span><span>Social</span><span>Design</span><span>Leads</span></div>
<svg class="chart" viewBox="0 0 400 170" preserveAspectRatio="none"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5a36" stop-opacity=".25"/><stop offset="1" stop-color="#ff5a36" stop-opacity="0"/></linearGradient></defs>
<path class="grid" d="M0 40H400M0 85H400M0 130H400"/><path fill="url(#g)" d="M0 148C50 140 70 118 115 122S185 100 225 86 300 74 330 48 380 26 400 18V170H0z"/><path class="line" pathLength="1" d="M0 148C50 140 70 118 115 122S185 100 225 86 300 74 330 48 380 26 400 18"/></svg>
<div class="flow"><span>Discover</span>{icon('arrow')}<span>Engage</span>{icon('arrow')}<span>Enquire</span></div>
</div>
<div class="float f1"><span class="ico">{icon('search')}</span><div><b>SEO</b><small>Get found on Google</small></div></div>
<div class="float f2"><span class="ico">{icon('pen')}</span><div><b>Creative</b><small>Design that connects</small></div></div>
<div class="float f3"><span class="ico">{icon('chat')}</span><div><b>New enquiry</b><small>via WhatsApp</small></div></div>
</div>
</div>
<div class="wrap strip">{"".join(f"<span>{s[2]}</span>" for s in SERVICES)}</div>
</section>

<section class="sec" id="about">
<div class="wrap about">
<div class="reveal"><p class="eyebrow">About us</p><h2>Your creative digital marketing partner</h2></div>
<div class="reveal">
<p class="big">We specialize in crafting innovative and effective digital marketing strategies tailored to meet the unique needs of our clients.</p>
<p>Trivia Digital Scoop Pvt. Ltd. is based in Pani Tanking, Birgunj. We bring marketing, design and technology under one roof, so a local shop, clinic, school or growing company can deal with one team from the first idea to the finished campaign.</p>
</div>
</div>
<div class="wrap pillars">
{"".join(f'<div class="reveal"><h3>{h}</h3><p>{p}</p></div>' for h,p in [("Creativity","Visuals and ideas that feel like your brand."),("Innovation","Practical use of new platforms and formats."),("Strategic thinking","A reason behind every post, page and rupee."),("Business growth","Work aimed at enquiries and customers."),("Customer focus","Your goals and your audience come first.")])}
</div>
</section>

<section class="sec tint" id="services">
<div class="wrap">
<header class="head reveal"><p class="eyebrow">Services</p><h2>Everything you need to grow online</h2><p>Pick one service or combine several into a single plan.</p></header>
<div class="grid svcs">{"".join(service_card(i+1,s) for i,s in enumerate(SERVICES))}</div>
</div>
</section>

<section class="sec dark" id="why">
<div class="wrap">
<header class="head reveal"><p class="eyebrow">Why choose us</p><h2>Built around your business</h2></header>
<div class="grid why">{"".join(f'<div class="reveal">{icon(i,"i big-i")}<h3>{h}</h3><p>{p}</p></div>' for i,h,p in WHY)}</div>
</div>
</section>

<section class="sec" id="work">
<div class="wrap">
<header class="head reveal"><p class="eyebrow">Our work</p><h2>Creative directions</h2><p>Concept designs that show our style of thinking. They are samples made for this website, not client projects.</p></header>
<div class="filters" role="group" aria-label="Filter work">{filters}</div>
<div class="grid works">{"".join(f'<figure class="work" data-cat="{c}"><div class="art {a}" aria-hidden="true">{art}</div><figcaption><span>{cat} · Concept</span><b>{t}</b></figcaption></figure>' for c,cat,t,a,art in WORK)}</div>
<p class="center">See our latest posts on <a href="{INSTA}" target="_blank" rel="noopener">Instagram</a> and <a href="{FB}" target="_blank" rel="noopener">Facebook</a>.</p>
</div>
</section>

<section class="sec tint" id="process">
<div class="wrap">
<header class="head reveal"><p class="eyebrow">Our process</p><h2>Four clear steps</h2></header>
<ol class="steps">{"".join(f'<li class="reveal"><span>{i+1}</span><h3>{h}</h3><p>{p}</p></li>' for i,(h,p) in enumerate(STEPS))}</ol>
</div>
</section>

<section class="cta">
<div class="wrap cta-in reveal">
<h2>Ready to take your business to the next level?</h2>
<p>Let's build a smarter digital strategy for your business.</p>
<div class="actions"><a class="btn btn-navy btn-lg" href="#contact">Talk to Our Team</a><a class="btn btn-white btn-lg" href="{WA}?text=Hello%20Trivia%20Digital%20Scoop%2C%20I%20would%20like%20to%20know%20more%20about%20your%20services." target="_blank" rel="noopener">{icon('chat')}WhatsApp Us</a></div>
</div>
</section>

<section class="sec" id="contact">
<div class="wrap contact">
<div class="reveal">
<p class="eyebrow">Contact</p><h2>Let's talk about your business</h2>
<p>Tell us what you need. A short note is enough to start.</p>
<ul class="info">
<li>{icon('phone')}<div><small>Phone</small><a href="tel:{TEL}">{PHONE}</a></div></li>
<li>{icon('chat')}<div><small>WhatsApp</small><a href="{WA}" target="_blank" rel="noopener">Chat with us</a></div></li>
<li>{icon('mail')}<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
<li>{icon('pin')}<div><small>Office</small><a href="https://www.google.com/maps/search/?api=1&query={MAP_Q}" target="_blank" rel="noopener">{ADDRESS}</a></div></li>
<li>{icon('clock')}<div><small>Business hours</small><span>10:00 AM – 6:00 PM</span></div></li>
</ul>
</div>
<form class="form reveal" id="form" action="https://formsubmit.co/{EMAIL}" method="POST" novalidate>
<input type="hidden" name="_subject" value="New website enquiry">
<input type="hidden" name="_template" value="table">
<p class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></p>
<div class="row">
<label>Your name *<input name="name" autocomplete="name" required minlength="2" maxlength="80"><em></em></label>
<label>Phone / WhatsApp *<input name="phone" type="tel" autocomplete="tel" required maxlength="20"><em></em></label>
</div>
<div class="row">
<label>Email<input name="email" type="email" autocomplete="email" maxlength="120"><em></em></label>
<label>Service<select name="service" id="service">{options}</select><em></em></label>
</div>
<label>How can we help? *<textarea name="message" rows="5" required minlength="10" maxlength="1500"></textarea><em></em></label>
<button class="btn btn-accent btn-lg" type="submit">Send enquiry</button>
<button class="btn btn-ghost" type="button" id="wa-send">Send by WhatsApp instead</button>
<p class="status" id="status" role="status" aria-live="polite"></p>
<p class="fine">Your details are sent to our email through FormSubmit and used only to reply to you.</p>
</form>
</div>
<div class="wrap map reveal"><iframe title="Map showing Trivia Digital Scoop in Pani Tanking, Birgunj" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={MAP_Q}&output=embed"></iframe></div>
</section>

<section class="sec tint" id="faq">
<div class="wrap narrow">
<header class="head reveal"><p class="eyebrow">FAQ</p><h2>Common questions</h2></header>
{"".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)}
</div>
</section>
</main>

<footer class="foot">
<div class="wrap foot-in">
<div>{logo}<p>A digital marketing and advertising agency in Birgunj, helping businesses with strategy, design, SEO and lead generation.</p>
<div class="social"><a href="{INSTA}" target="_blank" rel="noopener" aria-label="Instagram">{icon('insta')}</a><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{icon('fb')}</a><a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon('chat')}</a></div></div>
<div><h4>Explore</h4>{nav_links}</div>
<div class="f-svc"><h4>Services</h4>{"".join(f'<a href="#{s[0]}">{s[2]}</a>' for s in SERVICES)}</div>
<div><h4>Contact</h4><a href="tel:{TEL}">{PHONE}</a><a class="brk" href="mailto:{EMAIL}">{EMAIL}</a><span>{ADDRESS}</span><span>10:00 AM – 6:00 PM</span></div>
</div>
<div class="wrap legal">© <span id="year">2026</span> Trivia Digital Scoop Pvt. Ltd. All rights reserved.</div>
</footer>

<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 00-11.200 19.600L3 29l6.600-1.700A13 13 0 1016 3zm0 23.700a10.700 10.700 0 01-5.500-1.500l-.4-.2-3.9 1 1-3.8-.2-.4a10.700 10.700 0 119 4.900zm5.9-8c-.3-.2-1.900-.9-2.200-1s-.5-.2-.7.2-.8 1-1 1.200-.4.2-.7.1a8.800 8.800 0 01-4.400-3.800c-.3-.6.3-.5.9-1.700.1-.2.1-.4 0-.6l-1-2.400c-.3-.6-.5-.5-.7-.5h-.6a1.200 1.200 0 00-.9.4 3.6 3.6 0 00-1.100 2.700c0 1.6 1.2 3.100 1.300 3.300s2.300 3.500 5.500 4.900c2 .9 2.800.9 3.800.8.6-.1 1.900-.8 2.100-1.500s.3-1.400.2-1.500-.3-.2-.6-.4z"/></svg></a>
<script src="assets/main.js" defer></script>
</body>
</html>'''

(OUT / "index.html").write_text(page, encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}/</loc><lastmod>2026-12-12</lastmod></url>\n</urlset>\n')
(OUT / "assets/favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="11" fill="#0b1533"/><path d="M10 12h16v5h-5.5v13h-5V17H10z" fill="#fff"/><circle cx="29.5" cy="27.5" r="3.5" fill="#ff5a36"/></svg>')
print("built", len(page))
