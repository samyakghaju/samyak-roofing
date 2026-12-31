# Generates index.html. Edit the text and photos here, then run: python build.py
def ph(id, w, h, alt, extra='loading="lazy"'):
    u = f"https://images.unsplash.com/photo-{id}?auto=format&fit=crop&q=75"
    return f'<img src="{u}&w={w}&h={h}" srcset="{u}&w={w}&h={h} 1x, {u}&w={w*2}&h={h*2} 2x" width="{w}" height="{h}" alt="{alt}" {extra}>'

P = {  # icon paths, 24x24
 'phone':'<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 12l5 2v4a3 3 0 0 1-3 3A15 15 0 0 1 2 6a3 3 0 0 1 3-3z"/>',
 'arrow':'<path d="M6 12h12M13 7l5 5-5 5"/>',
 'badge':'<path d="M5 3h14v18l-3.5-2-3.5 2-3.5-2L5 21zM9 8h6M9 12h6"/>',
 'cloud':'<path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9.500a4.300 4.300 0 0 1-.5 8.500z"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'shield':'<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6zM8.500 12l2.500 2.500 4.500-5"/>',
 'home':'<path d="M3 11l9-8 9 8M6 9v11h12V9M10 20v-6h4v6"/>',
 'hammer':'<path d="M14 10L5 19l2 2 9-9M11 5l4-2 6 6-2 3-3-1-4-4z"/>',
 'drop':'<path d="M13 2L5 13h6l-1 9 8-12h-6z"/>',
 'building':'<path d="M4 21V5l9-2v18M13 9h7v12M2 21h20M8 8v.01M8 12v.01M8 16v.01M17 13v.01M17 17v.01"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/>',
 'calendar':'<path d="M4 6h16v15H4zM4 10h16M8 3v4M16 3v4"/>',
 'doc':'<path d="M6 3h9l4 4v14H6zM9 12h7M9 16h7"/>',
}
def ic(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'
def tile(n, c): return f'<span class="tile {c}">{ic(n)}</span>'
STAR = '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.700 7.300.700-5.500 4.800 1.700 7.200L12 17.600l-6.500 3.800 1.700-7.200L1.700 9.400 9 8.700z"/></svg>'
G = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.500c3.500 0 6.700 1.200 9.200 3.600l6.900-6.900A24 24 0 0 0 2.600 13.200l8 6.200A14.300 14.300 0 0 1 24 9.500z"/><path fill="#4285F4" d="M47 24.500c0-1.600-.2-3.100-.4-4.500H24v9h12.900a11 11 0 0 1-4.800 7.200l7.700 6A23.200 23.200 0 0 0 47 24.500z"/><path fill="#FBBC05" d="M10.500 28.600a14.500 14.500 0 0 1 0-9.200l-8-6.200a24 24 0 0 0 0 21.600z"/><path fill="#34A853" d="M24 48c6.500 0 11.900-2.100 15.900-5.800l-7.700-6A14.400 14.400 0 0 1 10.500 28.600l-8 6.200A24 24 0 0 0 24 48z"/></svg>'

MAN, WOMAN, M2, M3 = '1568602471122-7832951cc4c5','1758600434169-1c087303d401','1566753323558-f4e0952af115','1614023342667-6f060e9d1e04'
def av(id): return ph(id, 48, 48, '').replace('fit=crop', 'fit=facearea&facepad=2.5')
PHONE = '(800) 555-0148'
cta = f'<a class="cta" href="#contact"><span>Get free inspection</span><i>{ic("arrow")}</i></a>'
tel = f'<a class="tel" href="tel:+18005550148">{ic("phone")}{PHONE}</a>'
def rating(cls=''): return f'<div class="rating {cls}"><div class="pill">{av(MAN)}{av(WOMAN)}{av(M2)}<span class="g">{ic("home")}</span><b>{STAR}4.9</b></div><p>Sample rating<br><a href="#reviews">See all reviews</a></p></div>'
def head(eye, h, p, tag='h2'): return f'<header class="head"><p class="eye">{eye}</p><{tag}>{h}</{tag}><p>{p}</p></header>'

features = ''.join(f'<article class="feat">{tile(i,c)}<h3>{t}</h3><p>{d}</p>{ph(im,592,892,alt)}</article>' for i,c,t,d,im,alt in [
 ('badge','amber','Licensed &amp; insured','Every detail is handled by certified roofing professionals following the highest industry standards.','1646324554833-f0b6a479fa5d','Builder working on a timber roof frame'),
 ('cloud','sky','Built for weather','Premium materials and proven systems engineered to endure every season for decades.','1771200284827-9bbd7a310100','Snow-covered roof with dormer windows'),
 ('clock','violet','Respect for your time','Clear schedules, diligent crews, and a clean jobsite, without compromising the craft.','1587582423116-ec07293f0395','Worker in a hard hat on a building frame'),
 ('shield','green','Your home, protected','We treat every project as a long-term relationship, backed by an exceptional guarantee.','1715207422537-2549c75846b7','House gable against a blue sky')])

def svc(k,i,c,t,d,im,w,h,alt): return f'<a class="svc {k}" href="#contact"><div class="pic">{ph(im,w,h,alt)}{tile(i,c)}<span class="book">Book Now<i>{ic("arrow")}</i></span></div><div class="txt"><h3>{t}</h3><p>{d}</p></div></a>'
services = (
 '<div class="row r1">'
 + svc('low','home','green','Roof replacement','Upgrade an aging roof with a beautiful, durable system that elevates home value.','1763665814538-8ba04597286c',600,560,'Roofers laying dark tiles')
 + svc('high on','hammer','sky','Roof repair','We fix leaks, damaged shingles, flashing issues, and structural concerns before they grow.','1635424825057-7fb6dcd651ef',600,560,'Roofer repairing shingles with a drill')
 + svc('big','badge','orange','Roof installation','Expert installation for new residential and commercial construction, built to last.','1740825961434-e9287638592b',900,900,'Two workers in hard hats on a new tiled roof')
 + '</div><div class="row r2">'
 + svc('big','drop','sky','Storm damage repair','Rapid, thoughtful response after hail, wind, or severe weather events.','1633759593085-1eaeb724fc88',900,900,'Roofer stripping a damaged roof')
 + svc('high','building','violet','Commercial roofing','Dependable roofing systems for offices, retail, warehouses, and beyond.','1779941373840-a93f6e0d5db0',600,560,'Standing-seam metal roof')
 + svc('low','search','green','Free roof inspection','A complete assessment and honest recommendation, always without pressure.','1722619734320-9daad59bac19',600,560,'Inspector standing on a roof')
 + '</div>')

steps = ''.join(f'<li class="step {c}"><div class="card"><span class="num" aria-hidden="true">{n}</span>{tile(i,c)}{ph(im,720,540,alt)}<div class="txt"><h3>{t}</h3><p>{d}</p></div></div><p class="when">{w}</p><div class="ticks" aria-hidden="true"></div></li>' for n,c,i,t,d,w,im,alt in [
 ('01','sky','calendar','Schedule your free inspection',"Book online or by phone. We'll find a time that works for your life.",'Week 1','1632759145351-1d592919f522','Inspector on a brick house roof'),
 ('02','violet','doc','Receive a clear estimate','We inspect your roof and provide a transparent, no-obligation recommendation.','Week 2','1780445392484-5fb7d5610708','Hands measuring a roof edge'),
 ('03','orange','home','Enjoy expert installation','Our crew completes your project safely, efficiently, and with exceptional craftsmanship.','Ready Roof','1716583759963-1f570138a374','Finished blue shingle roof with a chimney')])

def who(id,n,s,r): return f'<div class="who">{av(id)}<p><b>{n}</b><span>{s}</span></p><em>{STAR}{r}</em></div>'
def quote(q,*w): return f'<figure class="quote"><svg class="qm" viewBox="0 0 60 40" aria-hidden="true"><circle cx="13" cy="27" r="13"/><path d="M0 27C0 12 9 2 24 0v6C16 8 12 13 12 20z"/><circle cx="47" cy="27" r="13"/><path d="M34 27C34 12 43 2 58 0v6C50 8 46 13 46 20z"/></svg><blockquote>“{q}”</blockquote>{who(*w)}</figure>'
# Pass video='clip.mp4' to give a card a play button. Without one it is just a photo.
def clip(id,alt,*w,video=''):
    pic = ph(id,592,940,alt).replace('fit=crop','fit=crop&crop=faces')
    if video: pic += '<span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg></span>'
    box = f'<button type="button" class="play" data-video="{video}" aria-label="Play {w[1]} review">{pic}</button>' if video else f'<div class="play">{pic}</div>'
    return f'<figure class="clip">{box}{who(*w)}</figure>'
reviews = (quote('Your first customer review goes here. Pick one about the crew or the finished roof.',M3,'Customer name','Plano, Texas','5.0')
 + clip(MAN,'Smiling man with curly hair and glasses',MAN,'Customer video','Dallas, Texas','4.9')
 + quote('Your second review goes here. One about storm damage or insurance works well.',M2,'Customer name','Frisco, Texas','4.8')
 + clip(WOMAN,'Smiling woman with long curly hair',WOMAN,'Customer video','McKinney, Texas','4.9'))

faq = ''.join(f'<details name="faq"{" open" if n==0 else ""}><summary>{q}<i aria-hidden="true"></i></summary><p>{a}</p></details>' for n,(q,a) in enumerate([
 ('How much does roof replacement cost?','Roof replacement cost depends on your roof size, material selection, pitch, and any underlying repairs. During your free roof inspection, our licensed roofing contractors provide a detailed, transparent estimate with no surprise fees.'),
 ('How long does a roofing project take?','Most homes are finished within a few days once work starts. Larger roofs, structural repairs, and bad weather can add time, and we agree the schedule with you first.'),
 ('Do you work with insurance claims?','Yes. We document the damage, share photos and a written estimate, and speak with your adjuster so the claim is easier for you.'),
 ('What roofing materials do you install?','We install asphalt shingle, metal, and tile roofs. At your inspection we explain which suits your home, climate, and budget.'),
 ('Do you offer emergency roof repairs?','Yes. Call us after a storm or sudden leak and we will arrange a visit to protect your home and plan the repair.')]))

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Samyak Roofing | Roofing Experts</title>
<meta name="description" content="Professional roof repair and replacement. Durable craftsmanship, premium materials, and honest pricing.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#031032">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders:opsz,wght@10..72,400..700&family=Outfit:wght@200..600&display=swap">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<section class="hero" id="home">
  <nav class="nav" aria-label="Main">
    <a class="logo" href="#home">Sam<i>y</i>a<i>k</i></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="links" aria-label="Menu"><span></span><span></span></button>
    <div class="links" id="links"><a href="#home" aria-current="page">Home</a><a href="#services">Services</a><a href="#process">Our process</a><a href="#reviews">Reviews</a><a href="#faq">FAQs</a></div>
    <div class="acts">{tel}{cta}</div>
  </nav>
  <div class="intro">
    <h1>North Texas<br>Roofing Experts.</h1>
    <p>Protect your home with professional roof repair &amp; replacement services. Durable craftsmanship, premium materials, and honest pricing, every time.</p>
    <div class="acts">{cta}{tel}</div>
    {rating()}
  </div>
  <div class="scene">{ph('1774399450606-34aaab2cdf3e',1440,900,'House with an orange tiled roof','fetchpriority="high"').replace('fit=crop','fit=crop&crop=focalpoint&fp-x=.45&fp-y=.7&fp-z=1.45')}</div>
  <dl class="stats"><div><dt>Years of experience</dt><dd>24+</dd></div><div><dt>Roofs completed</dt><dd>12k+</dd></div><div><dt>Average rating</dt><dd>4.9/5</dd></div><div><dt>Customer support</dt><dd>100%</dd></div></dl>
</section>
<main>
  <section class="panel" id="about">{head('The Samyak difference','Roofing Expertise,<br>Without The Runaround.','We bring a straightforward, deeply considered approach to every roof we touch.')}<div class="feats">{features}</div><div class="mid">{cta}</div></section>
  <section class="panel lime" id="services">{head('What we do','Every Property<br>Deserves A Solid Roof.','Complete roofing solutions for the home, the business, and every day in between.')}{services}</section>
  <section class="panel" id="process">{head('A simpler process','Getting A New Roof Has<br>Never Been Easier.','No pressure. No confusing jargon. Just a clear path to a protected home.')}<ol class="steps">{steps}</ol></section>
  <section class="panel lime left" id="reviews"><div class="split">{head('From our neighbors','Trust Is Earned One<br>Roof At A Time.','Your real customer reviews go here.')}{rating('dark')}</div><div class="revs">{reviews}</div></section>
  <section class="panel left last" id="faq"><div class="faqs"><div>{head('Quick help','Questions, Answered.','Planning a roofing project can feel overwhelming. Here are a few of the things homeowners ask us most.')}{ph('1635424709961-f3a150459ad4',1240,710,'Roofer fixing shingles in place')}</div><div class="acc">{faq}</div></div></section>
</main>
<section class="closing" id="contact">
  <div class="intro">
    <p class="eye">Your roof. Our responsibility.</p>
    <h2>Ready To Protect<br>Your Home?</h2>
    <p>Schedule your free roof inspection today and receive a detailed estimate from experienced roofing professionals you can trust.</p>
    <form class="ask" id="ask">
      <label>Name<input name="name" autocomplete="name" required></label>
      <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
      <label>ZIP code<input name="zip" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{{5}}" title="5-digit ZIP code" required></label>
      <button type="submit">Get free inspection</button>
      <p role="status">Sample form: nothing you type is sent.</p>
    </form>
    {tel}
    <ul class="perks"><li>{tile('badge','green')}Licensed &amp; Insured</li><li>{tile('shield','violet')}Free, no-pressure estimate</li><li>{tile('drop','sky')}Fast response times</li></ul>
  </div>
  <div class="scene">{ph('1684962654190-b1f1cc7095c9',1440,960,'Brick chimney on a tiled roof')}</div>
</section>
<footer>
  <div class="top"><div><a class="logo" href="#home">Sam<i>y</i>a<i>k</i></a><p>Local roofing experts protecting homes and businesses across North Texas.</p></div>
  <nav aria-label="Footer"><a href="#home">Home</a><a href="#services">Services</a><a href="#about">About</a><a href="#reviews">Reviews</a><a href="#contact">Contact</a></nav></div>
  <div class="base"><span>© 2026 Samyak Roofing. Sample website by <a href="https://samyakghaju.com.np">Samyak Ghaju</a>: reviews, figures and contact details are examples.</span><span>Mon–Sat, 7am–7pm · {PHONE} · hello@example.com</span></div>
</footer>
<dialog id="clip" aria-label="Customer review"><button type="button" class="close" aria-label="Close">×</button><div></div></dialog>
<script src="script.js"></script>
</body>
</html>'''
import pathlib
pathlib.Path(__file__).with_name('index.html').write_text(html, encoding='utf-8', newline='\r\n')
