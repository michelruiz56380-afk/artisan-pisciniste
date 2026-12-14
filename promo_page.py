# -*- coding: utf-8 -*-
"""Page /promo : « Pack Confort offert » (offre fabricant, fin 31/12/2026).
Importé par build.py, qui fournit le contexte (OUT, A, url, page, nav, FOOTER, ORG, DOMAIN, PROD, html, Image)."""

DEADLINE_ISO = '2026-12-31T23:59:59+01:00'   # commande avant le 31/12/2026 (heure de Paris)
DELIVERY_TXT = '31 mars 2027'
EXCLUS = ['Palma', 'Tanna', 'Palaos', 'Wallis', 'Mahé', 'Minorque']

PRODUCTS = [
    dict(key='electro', name='Électrolyseur Véga Salt', tag='Traitement au sel',
         pts=['Nouvelle cellule autonettoyante', 'Injection de pH intégrée, montage sans by-pass',
              'Électrodes en plaques pleines', 'Contact couverture automatique intégré']),
    dict(key='regul', name='Régulateur de pH Véga 3', tag='pH automatique',
         pts=['Pompe péristaltique proportionnelle 3 l/h', 'Livré avec colliers de prise en charge D50', 'Affichage LCD']),
    dict(key='bache', name='Bâche à barres Luxe', tag='Sécurité NF P90-308',
         pts=['PVC renforcé 580 g/m²', 'Coloris sable, bandes anti-abrasion interchangeables',
              'Cliquets de tension inox, attaches rapides', 'Sangles anti-feuilles, livrée avec manivelle'], photo=True),
    dict(key='robot', name='Robot Aiper Scuba N1', tag='Nettoyage sans fil',
         pts=['Nettoie fond, parois et ligne d\'eau', 'Brosse avant active, panier filtrant 3,5 l',
              'Sans fil sur batterie, jusqu\'à 150 min d\'autonomie']),
]

PROMO_CSS = r"""
/* ---------- page promo ---------- */
.nav-promo{display:inline-flex;align-items:center;gap:7px;font-weight:600}
.nav-promo i{width:7px;height:7px;border-radius:50%;background:#ff6b4a;box-shadow:0 0 0 0 rgba(255,107,74,.6)}
@media (prefers-reduced-motion:no-preference){.nav-promo i{animation:promoPing 1.8s ease-out infinite}}
@keyframes promoPing{0%{box-shadow:0 0 0 0 rgba(255,107,74,.6)}100%{box-shadow:0 0 0 9px rgba(255,107,74,0)}}
.promo-hero{position:relative;overflow:hidden;isolation:isolate;padding-block:calc(var(--navh) + clamp(56px,8vw,96px)) clamp(64px,9vw,110px);text-align:center;color:#fff;
  background:radial-gradient(90% 70% at 50% -10%,#2a3f9e 0%,rgba(27,42,120,0) 70%),radial-gradient(60% 60% at 90% 100%,rgba(70,201,230,.35),transparent 70%),var(--deep)}
.promo-hero::before{content:"";position:absolute;inset:-20%;z-index:-1;opacity:.18;background:repeating-radial-gradient(circle at 30% 120%,transparent 0 22px,rgba(255,255,255,.5) 23px 24px,transparent 25px 48px)}
.urgent{display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border-radius:999px;background:rgba(255,107,74,.16);color:#ffb4a3;font-weight:600;font-size:14px;box-shadow:inset 0 0 0 1px rgba(255,107,74,.45)}
.urgent i{width:8px;height:8px;border-radius:50%;background:#ff6b4a}
@media (prefers-reduced-motion:no-preference){.urgent i{animation:promoPing 1.6s ease-out infinite}}
.promo-hero h1{font-size:clamp(46px,9vw,112px);font-weight:700;line-height:.98;letter-spacing:-.035em;margin:22px auto 0;max-width:12ch}
.promo-hero h1 span{background:linear-gradient(100deg,#7fe2f3,#4f70ff 60%,#b9c6ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.promo-hero .lede{margin:22px auto 0;color:rgba(255,255,255,.82);max-width:44ch}
.countdown{display:flex;justify-content:center;gap:clamp(6px,2vw,16px);margin:36px auto 0}
.countdown div{flex:0 1 104px;min-width:0;padding:16px 10px 12px;border-radius:20px;background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.countdown b{display:block;font-family:var(--display);font-size:clamp(34px,6vw,56px);font-weight:700;letter-spacing:-.03em;font-variant-numeric:tabular-nums;line-height:1}
.countdown span{font-size:clamp(9px,2.4vw,12px);letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.65)}
.promo-hero .ctas{margin-top:34px}
.promo-hero .deadline{margin-top:18px;font-size:14px;color:rgba(255,255,255,.7)}
.pack{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
@media (max-width:1000px){.pack{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.pack{grid-template-columns:1fr}}
.prod{background:var(--card);border:1px solid var(--line);border-radius:26px;overflow:hidden;display:flex;flex-direction:column;min-width:0;transition:transform .5s cubic-bezier(.2,.8,.2,1),box-shadow .5s}
.prod:hover{transform:translateY(-4px);box-shadow:0 30px 60px -34px rgba(5,10,31,.45)}
.prod .ph{aspect-ratio:4/3;width:100%;overflow:hidden;padding:22px;background:radial-gradient(80% 80% at 50% 30%,#ffffff,#e9eef7)}
.prod .ph img{display:block;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 18px 22px rgba(5,10,31,.22))}
.prod .ph.photo{padding:0}
.prod .ph.photo img{width:100%;height:100%;object-fit:cover;filter:none}
.prod .tx{padding:20px 22px 24px;display:grid;gap:8px}
.prod .tg{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--link)}
.prod h3{font-size:21px;font-weight:650;letter-spacing:-.015em}
.prod ul{margin:4px 0 0;padding-left:1.05em;color:var(--ink-2);font-size:15px;display:grid;gap:4px}
.prod .free{justify-self:start;margin-top:6px;font-size:13px;font-weight:700;color:#1f9d55;background:rgba(31,157,85,.1);padding:4px 10px;border-radius:999px}
.steps2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:8px}
@media (max-width:760px){.steps2{grid-template-columns:1fr}}
.steps2 div{border-top:2px solid var(--ink);padding-top:16px}
.steps2 b{display:block;font-family:var(--display);font-size:22px;letter-spacing:-.02em;margin:4px 0 6px}
.steps2 small{font:600 13px var(--text);color:var(--link)}
.steps2 p{color:var(--ink-2);font-size:15px}
.bar{height:10px;border-radius:99px;background:var(--line);overflow:hidden;margin-top:28px}
.bar span{display:block;height:100%;width:var(--p,50%);background:linear-gradient(90deg,#ff6b4a,#ffb347);border-radius:99px}
.bar-lbl{display:flex;justify-content:space-between;font-size:13px;color:var(--ink-2);margin-top:8px}
.cond{background:var(--mist);border-radius:22px;padding:22px 26px;font-size:15px;color:var(--ink-2);display:grid;gap:8px;max-width:820px}
.cond b{color:var(--ink)}
.promo-form{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,5vw,64px);align-items:start}
@media (max-width:860px){.promo-form{grid-template-columns:1fr}}
.stickybar{position:fixed;left:0;right:0;bottom:0;z-index:40;display:none;align-items:center;gap:12px;justify-content:space-between;
  padding:12px var(--gr) calc(12px + env(safe-area-inset-bottom,0px)) var(--gl);background:rgba(5,10,31,.92);color:#fff;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);font-size:14px}
.stickybar b{color:#ffb4a3}
.stickybar .pill{padding:9px 16px;font-size:14px;white-space:nowrap;flex:0 0 auto}
@media (max-width:760px){.stickybar.on{display:flex}}
.expired .countdown,.expired .urgent{display:none}
"""

PROMO_JS = r"""
(()=>{
const end=new Date(document.body.dataset.deadline).getTime(), start=new Date('2026-12-01T00:00:00+01:00').getTime();
const $=id=>document.getElementById(id), pad=n=>String(n).padStart(2,'0');
const els={d:$('cd-d'),h:$('cd-h'),m:$('cd-m'),s:$('cd-s')};
function tick(){
  const left=end-Date.now();
  if(left<=0){document.body.classList.add('expired');
    $('promo-title').innerHTML='L’offre Pack Confort <span>est terminée.</span>';
    $('promo-lede').textContent='Merci pour votre intérêt. Contactez-nous pour connaître les offres en cours.';
    document.querySelectorAll('[data-left]').forEach(e=>e.textContent='Offre terminée');
    const sb=$('stickybar'); if(sb) sb.remove(); return false;}
  const d=Math.floor(left/864e5),h=Math.floor(left%864e5/36e5),m=Math.floor(left%36e5/6e4),s=Math.floor(left%6e4/1e3);
  els.d.textContent=d;els.h.textContent=pad(h);els.m.textContent=pad(m);els.s.textContent=pad(s);
  const txt=d>1?`Plus que ${d} jours`:(d===1?'Plus que 1 jour':'Dernier jour');
  document.querySelectorAll('[data-left]').forEach(e=>e.textContent=txt);
  const p=Math.min(100,Math.max(0,(Date.now()-start)/(end-start)*100)); const bar=$('bar'); if(bar) bar.style.setProperty('--p',p.toFixed(1)+'%');
  return true;
}
if(tick()) setInterval(tick,1000);
const sb=$('stickybar'), form=$('promo-devis');
let formVisible=false;
const upd=()=>{if(sb)sb.classList.toggle('on',!formVisible&&scrollY>500);};
if(sb&&form) new IntersectionObserver(([e])=>{formVisible=e.isIntersecting;upd();}).observe(form);
addEventListener('scroll',upd,{passive:true});
/* formulaire : mêmes règles que sur l'accueil, la demande arrive dans le CRM avec le type « Pack Confort » */
if(form){
  const rules={nom:v=>v.length>=2||'Indiquez votre nom et prénom.',
    tel:v=>v.replace(/\D/g,'').length>=10||'Indiquez un numéro de téléphone complet (10 chiffres).',
    email:v=>/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)||'Indiquez une adresse e-mail valide.',
    commune:v=>v.length>=2||'Indiquez la commune du chantier.',
    message:v=>v.length>=5||'Décrivez votre projet en quelques mots.'};
  form.querySelectorAll('[aria-describedby]').forEach(el=>el.addEventListener('input',()=>{el.setAttribute('aria-invalid','false');const e=$(el.getAttribute('aria-describedby'));if(e)e.textContent='';}));
  form.addEventListener('submit',async e=>{
    e.preventDefault();const out=$('promo-sent'),btn=form.querySelector('[type=submit]');out.hidden=false;let first=null;
    for(const k in rules){const el=form.elements[k],r=rules[k](el.value.trim()),ok=r===true;el.setAttribute('aria-invalid',ok?'false':'true');$('pe-'+k).textContent=ok?'':r;if(!ok&&!first)first=el;}
    if(first){out.textContent='Merci de compléter les champs signalés en rouge.';first.focus();return;}
    btn.disabled=true;out.textContent='Envoi en cours…';
    try{const r=await fetch(form.action,{method:'POST',body:new FormData(form),headers:{'Accept':'application/json'}});const j=await r.json();
      if(j.ok){form.reset();out.textContent='Merci, votre demande est bien partie. Olivier vous rappelle rapidement pour organiser la visite.';}
      else out.textContent=j.error||"L'envoi a échoué. Appelez directement le 06 52 08 92 19.";}
    catch(err){out.textContent="L'envoi a échoué. Appelez directement le 06 52 08 92 19.";}
    btn.disabled=false;});
}
})();
"""


def build_promo(ctx):
    OUT, A, url, page, nav, FOOTER, ORG, DOMAIN, PROD, html, Image, S = (ctx[k] for k in
        ['OUT', 'A', 'url', 'page', 'nav', 'FOOTER', 'ORG', 'DOMAIN', 'PROD', 'html', 'Image', 'S'])
    imgs = {}
    for p in PRODUCTS:
        k = p['key']
        if p.get('photo'):
            im = Image.open(f'{S}/promo/p-{k}.jpg').convert('RGB'); im.thumbnail((900, 900))
            im.save(f'{OUT}/assets/img/promo-{k}.webp', 'WEBP', quality=78)
        else:
            im = Image.open(f'{S}/promo/p-{k}.png').convert('RGBA'); im.thumbnail((640, 640))
            im.save(f'{OUT}/assets/img/promo-{k}.webp', 'WEBP', quality=85)
        imgs[k] = (f'{A}img/promo-{k}.webp', im.width, im.height)
    og = f'{DOMAIN}/assets/img/og-promo.jpg'   # produit par make_promo_visuals.py

    cards = ''
    for p in PRODUCTS:
        src, w, h = imgs[p['key']]
        cards += (f'<article class="prod up"><div class="ph{" photo" if p.get("photo") else ""}"><img src="{src}" alt="{html.escape(p["name"])}" width="{w}" height="{h}" loading="lazy"></div>'
                  f'<div class="tx"><span class="tg">{html.escape(p["tag"])}</span><h3>{html.escape(p["name"])}</h3>'
                  '<ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in p['pts']) + '</ul><span class="free">Offert</span></div></article>')
    excl = ', '.join(EXCLUS[:-1]) + ' et ' + EXCLUS[-1]
    req = '<abbr class="req" title="obligatoire">*</abbr>'
    body = f'''{nav(current='Promo')}
<main>
<header class="promo-hero" id="top">
  <div class="wrap">
    <span class="urgent"><i></i><span data-left>Plus que quelques jours</span> · jusqu'au 31 décembre</span>
    <h1 id="promo-title">Pack Confort <span>offert.</span></h1>
    <p class="lede" id="promo-lede">Pour toute piscine coque commandée avant le 31 décembre 2026 : électrolyseur au sel, régulation de pH, bâche de sécurité et robot de nettoyage, offerts.</p>
    <div class="countdown" role="timer" aria-label="Temps restant avant la fin de l'offre">
      <div><b id="cd-d">–</b><span>jours</span></div><div><b id="cd-h">–</b><span>heures</span></div>
      <div><b id="cd-m">–</b><span>minutes</span></div><div><b id="cd-s">–</b><span>secondes</span></div>
    </div>
    <div class="ctas"><a class="pill pill-brand mag" href="#devis-promo">Réserver ma visite</a><a class="pill pill-glass" href="#pack">Voir le contenu du pack</a></div>
    <p class="deadline">Commande avant le 31/12/2026 · livraison de la piscine avant le {DELIVERY_TXT}*</p>
  </div>
</header>

<section class="band" id="pack">
  <div class="wrap">
    <div class="head up"><span class="eyebrow">Le Pack Confort</span><h2 class="h-l">Quatre équipements.<br>Offerts.</h2>
      <p class="lede">De quoi profiter d'une eau saine, d'un bassin sécurisé et propre, sans manipulation de produits, dès la mise en eau.</p></div>
    <div class="pack">{cards}</div>
  </div>
</section>

<section class="band mist">
  <div class="wrap">
    <div class="head up"><span class="eyebrow">Calendrier</span><h2 class="h-l">Le temps presse.</h2></div>
    <div class="steps2">
      <div><small>Aujourd'hui</small><b>Visite et devis</b><p>Olivier vient voir votre terrain et vous remet un devis détaillé, gratuitement.</p></div>
      <div><small>Avant le 31 décembre 2026</small><b>Commande</b><p>Votre piscine coque est commandée : le Pack Confort vous est acquis.</p></div>
      <div><small>Avant le {DELIVERY_TXT}</small><b>Livraison</b><p>La piscine est livrée, puis posée pour une baignade dès les beaux jours.</p></div>
    </div>
    <div class="bar"><span id="bar"></span></div>
    <div class="bar-lbl"><span>1er décembre</span><span data-left>…</span><span>31 décembre</span></div>
  </div>
</section>

<section class="band" id="devis-promo">
  <div class="wrap promo-form">
    <div>
      <span class="eyebrow">Profiter de l'offre</span>
      <h2 class="h-l" style="margin-top:14px">Réservez votre visite avant le 31 décembre.</h2>
      <p class="lede" style="margin-top:18px">Laissez vos coordonnées : Olivier vous rappelle pour fixer une visite et préparer votre devis, Pack Confort inclus.</p>
      <div class="cond" style="margin-top:28px">
        <p><b>Conditions de l'offre*</b></p>
        <p>Un Pack Confort offert pour l'achat d'une piscine coque de notre gamme fabriquée en France, <b>hors modèles {excl}</b>, commandée avant le 31/12/2026, avec une livraison de la piscine avant le {DELIVERY_TXT}.</p>
        <p>Vous cherchez une mini piscine ? <a href="{('/' if PROD else 'index.html')}#mini-piscine">La Tanna est proposée à 9 950 € TTC livrée</a>.</p>
      </div>
    </div>
    <form id="promo-devis" method="post" action="{'/contact.php' if PROD else '#'}" novalidate>
      <input type="hidden" name="type" value="Pack Confort (promo)">
      <label for="p-nom"><span>Nom et prénom {req}</span><input id="p-nom" name="nom" autocomplete="name" required aria-describedby="pe-nom"><small class="err" id="pe-nom"></small></label>
      <label for="p-tel"><span>Téléphone {req}</span><input id="p-tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="pe-tel"><small class="err" id="pe-tel"></small></label>
      <label class="full" for="p-mail"><span>E-mail {req}</span><input id="p-mail" name="email" type="email" autocomplete="email" required aria-describedby="pe-email"><small class="err" id="pe-email"></small></label>
      <label class="full" for="p-com"><span>Commune du chantier {req}</span><input id="p-com" name="commune" autocomplete="address-level2" placeholder="ex. Vannes, Ploërmel, Questembert" required aria-describedby="pe-commune"><small class="err" id="pe-commune"></small></label>
      <label class="full" for="p-msg"><span>Votre projet {req}</span><textarea id="p-msg" name="message" placeholder="Taille souhaitée, modèle qui vous intéresse, accès au terrain…" required aria-describedby="pe-message">Je souhaite profiter du Pack Confort offert. </textarea><small class="err" id="pe-message"></small></label>
      <div class="hp" aria-hidden="true"><label for="p-site">Site web<input id="p-site" name="site" tabindex="-1" autocomplete="off"></label></div>
      <p class="consent">Vos informations servent uniquement à répondre à votre demande. <a href="{url('terms-and-conditions')}">En savoir plus</a>.</p>
      <button class="pill pill-brand" type="submit">Réserver ma visite</button>
      <p class="sent" id="promo-sent" hidden></p>
    </form>
  </div>
</section>
</main>
<div class="stickybar" id="stickybar"><span><b data-left>…</b> pour le Pack Confort offert</span><a class="pill pill-brand" href="#devis-promo">J'en profite</a></div>
{FOOTER}'''
    ld = [{"@context": "https://schema.org", **ORG},
          {"@context": "https://schema.org", "@type": "WebPage", "name": "Pack Confort offert", "url": DOMAIN + "/promo",
           "description": "Pack Confort offert pour toute piscine coque commandée avant le 31 décembre 2026.", "publisher": {"@id": DOMAIN + "/#entreprise"}}]
    page('promo.html', 'Pack Confort offert jusqu\'au 31 décembre | Artisan Pisciniste',
         "Électrolyseur au sel, régulation de pH, bâche de sécurité et robot offerts pour toute piscine coque commandée avant le 31 décembre 2026 dans le Morbihan. Offre à durée limitée.",
         'promo', og, body, ld, scripts=f'<script>{PROMO_JS}</script>', body_class=f'promo" data-deadline="{DEADLINE_ISO}')
