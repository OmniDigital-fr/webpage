#!/usr/bin/env python3
"""Gera index.html (PT) e fr.html (FR) a partir do mesmo modelo.

Uso: python3 _build.py   (a partir da pasta pjc/)
Editar os textos nos dicionários PT e FR e voltar a correr.
"""
import json
from pathlib import Path

SITE = "https://pjc.omnidigital.fr"
EMAIL = "pjcosta47.pro@gmail.com"
PHONE = "+33678005983"

SOCIAL = {
    "instagram": "https://www.instagram.com/pjcosta47/",
    "facebook": "https://www.facebook.com/1358263484040432",
    "tiktok": "https://www.tiktok.com/@pcosta47",
}

PROJECTS = [
    {
        "key": "sbe", "name": "SBE Boutique", "img": "media/sbe.webp",
        "url": "https://www.sbe-boutique.com/",
        "instagram": "https://www.instagram.com/sbe_boutique/",
        "facebook": "https://www.facebook.com/profile.php?id=61595746539202",
        # Em francês, o Facebook da SBE é a página "Santé et Bien Etre".
        "facebook_fr": "https://www.facebook.com/profile.php?id=100094624795085",
        "facebook_fr_name": "Santé et Bien Etre",
    },
    {
        "key": "broken", "name": "Broken Arms", "img": "media/broken.webp",
        "url": "https://www.brokenarms.fr/",
        "instagram": "https://www.instagram.com/brokenarms_lifestyle/",
        "facebook": "https://www.facebook.com/profile.php?id=61595688309415",
    },
    {
        "key": "omni", "name": "Omni Digital", "img": "media/omni.webp",
        "url": "https://www.omnidigital.fr/",
        "instagram": "https://www.instagram.com/omnidigital.agence/",
        "facebook": "https://www.facebook.com/profile.php?id=61581452367649",
    },
]

PT = {
    "lang": "pt-PT", "og_locale": "pt_PT", "file": "index.html", "url": f"{SITE}/",
    "title": "Paulo Da Costa | SBE Boutique, Broken Arms e Omni Digital",
    "description": "Perfil de Paulo Da Costa: novidades da SBE Boutique (perfumaria), da Broken Arms (streetwear biker) e da Omni Digital (sites e SEO). Visita as lojas ou fala comigo.",
    "lang_label": "Idioma",
    "role": "Comércio online · Marketing digital",
    "intro": "Neste perfil partilho as novidades das minhas duas lojas online e da minha agência digital. Escolhe abaixo o que te interessa.",
    "socials_label": "Segue-me nas redes sociais",
    "contact_cta": "Falar comigo",
    "projects_title": "Os meus projetos",
    "projects_lead": "Toca num cartão para visitar o site.",
    "follow": "Seguir no",
    "projects": {
        "sbe": {
            "category": "Perfumaria e cosmética",
            "text": "Perfumes, maquilhagem e cuidados de pele selecionados.",
            "perk": "Envio grátis a partir de 75 € (PT e FR)",
            "alt": "Frasco do perfume Infinite Force",
            "cta": "Visitar a loja",
        },
        "broken": {
            "category": "Streetwear biker",
            "text": "T-shirts, sweats, joias e canecas inspiradas na liberdade e na irmandade biker.",
            "perk": "Entrega grátis a partir de 40 € em França",
            "alt": "Mota estacionada numa estrada ao pôr do sol",
            "cta": "Visitar a loja",
        },
        "omni": {
            "category": "Agência digital",
            "text": "Criação de sites, SEO, Google Maps e visibilidade no ChatGPT e outros motores de IA.",
            "perk": "Diagnóstico gratuito",
            "alt": "Equipa a trabalhar em computadores portáteis",
            "cta": "Visitar o site",
        },
    },
    "contact_title": "Vamos falar?",
    "contact_text": "Uma pergunta sobre uma encomenda ou um projeto? Fala diretamente comigo.",
    "call": "Ligar",
    "email": "E-mail",
    "footer": "Paulo Da Costa",
    "job": "Empreendedor em comércio online e marketing digital",
}

FR = {
    "lang": "fr-FR", "og_locale": "fr_FR", "file": "fr.html", "url": f"{SITE}/fr.html",
    "title": "Paulo Da Costa | SBE Boutique, Broken Arms et Omni Digital",
    "description": "Profil de Paulo Da Costa : actus de SBE Boutique (parfumerie), Broken Arms (streetwear biker) et Omni Digital (sites et SEO). Visitez les boutiques ou contactez-moi.",
    "lang_label": "Langue",
    "role": "E-commerce · Marketing digital",
    "intro": "Sur ce profil, je partage les nouveautés de mes deux boutiques en ligne et de mon agence digitale. Choisissez ce qui vous intéresse ci-dessous.",
    "socials_label": "Suivez-moi sur les réseaux sociaux",
    "contact_cta": "Me contacter",
    "projects_title": "Mes projets",
    "projects_lead": "Touchez une carte pour visiter le site.",
    "follow": "Suivre sur",
    "projects": {
        "sbe": {
            "category": "Parfumerie et cosmétique",
            "text": "Parfums, maquillage et soins de la peau sélectionnés.",
            "perk": "Livraison offerte dès 75 € (FR et PT)",
            "alt": "Flacon du parfum Infinite Force",
            "cta": "Visiter la boutique",
        },
        "broken": {
            "category": "Streetwear biker",
            "text": "T-shirts, sweats, bijoux et mugs inspirés par la liberté et la fraternité biker.",
            "perk": "Livraison offerte dès 40 € en France",
            "alt": "Moto garée au bord d'une route au coucher du soleil",
            "cta": "Visiter la boutique",
        },
        "omni": {
            "category": "Agence digitale",
            "text": "Création de sites, SEO, Google Maps et visibilité sur ChatGPT et les autres moteurs IA.",
            "perk": "Diagnostic gratuit",
            "alt": "Équipe travaillant sur des ordinateurs portables",
            "cta": "Visiter le site",
        },
    },
    "contact_title": "On en parle ?",
    "contact_text": "Une question sur une commande ou un projet ? Écrivez-moi directement.",
    "call": "Appeler",
    "email": "E-mail",
    "footer": "Paulo Da Costa",
    "job": "Entrepreneur en e-commerce et marketing digital",
}

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-instagram" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/></symbol>
<symbol id="i-facebook" viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8.2h2.8l.4-3.3h-3.2V8.4c0-.9.3-1.6 1.6-1.6h1.7V3.9a23 23 0 0 0-2.5-.1c-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3v3.3h2.8V22h3.4z"/></symbol>
<symbol id="i-tiktok" viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3c.3 2.3 1.7 3.8 4 4v3.3a7.7 7.7 0 0 1-4-1.2v6.2a6.2 6.2 0 1 1-5.4-6.1v3.4a2.9 2.9 0 1 0 2.1 2.8V3h3.3z"/></symbol>
<symbol id="i-whatsapp" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3.5 20.5l1.4-4.1a8.5 8.5 0 1 1 3.2 3z"/><path d="M9 8.5c0 3.3 3 6.5 6.5 6.5l1-1.6-2-1-1 .8c-1.1-.5-2-1.4-2.6-2.6l.8-1-1-2z" fill="currentColor" stroke-width="1"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M21 16.5v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 1.1 3.8 2 2 0 0 1 3.1 1.6h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L7 9.5a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2z"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="m3 6.5 9 6.5 9-6.5"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
</svg>"""


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def card(p, t, eager):
    c = t["projects"][p["key"]]
    fr = t["lang"] == "fr-FR"
    fb = p.get("facebook_fr", p["facebook"]) if fr else p["facebook"]
    fb_name = p.get("facebook_fr_name", p["name"]) if fr else p["name"]
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f"""<article class="card {p['key']}">
<div class="photo"><img src="{p['img']}" alt="{esc(c['alt'])}" width="960" height="600" {loading} decoding="async"></div>
<div class="details">
<p class="category">{c['category']}</p>
<h3>{p['name']}</h3>
<p>{c['text']}</p>
<p class="perk">{c['perk']}</p>
<div class="card-actions">
<a class="btn btn-solid card-link" href="{p['url']}">{c['cta']} {icon('arrow', 'icon arrow')}</a>
<a class="btn" href="{p['instagram']}" aria-label="{t['follow']} Instagram: {p['name']}">{icon('instagram')}<span>Instagram</span></a>
<a class="btn" href="{fb}" aria-label="{t['follow']} Facebook: {fb_name}">{icon('facebook')}<span>Facebook</span></a>
</div>
</div>
</article>"""


def page(t):
    is_pt = t["lang"] == "pt-PT"
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Paulo Da Costa",
        "url": t["url"],
        "image": f"{SITE}/paulo.jpg",
        "jobTitle": t["job"],
        "email": f"mailto:{EMAIL}",
        "telephone": PHONE,
        "sameAs": list(SOCIAL.values()),
        "owns": [{"@type": "Organization", "name": p["name"], "url": p["url"]} for p in PROJECTS],
    }
    cards = "\n".join(card(p, t, i == 0) for i, p in enumerate(PROJECTS))
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{esc(t['description'])}">
<meta name="theme-color" content="#141615">
<link rel="canonical" href="{t['url']}">
<link rel="alternate" hreflang="pt-PT" href="{SITE}/">
<link rel="alternate" hreflang="fr-FR" href="{SITE}/fr.html">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Paulo Da Costa">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:locale:alternate" content="{FR['og_locale'] if is_pt else PT['og_locale']}">
<meta property="og:title" content="{esc(t['title'])}">
<meta property="og:description" content="{esc(t['description'])}">
<meta property="og:url" content="{t['url']}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Paulo Da Costa · SBE Boutique · Broken Arms · Omni Digital">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="style.css?v=5">
<script src="language.js"></script>
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
{SPRITE}
<div class="wrap">
<header class="hero">
<nav class="language" aria-label="{t['lang_label']}">
<a href="./?lang=pt" lang="pt-PT" hreflang="pt-PT"{' aria-current="page"' if is_pt else ''}>PT</a>
<a href="fr.html" lang="fr-FR" hreflang="fr-FR"{'' if is_pt else ' aria-current="page"'}>FR</a>
</nav>
<img class="portrait" src="paulo.jpg" alt="Paulo Da Costa" width="150" height="150">
<h1>Paulo <span>Da Costa</span></h1>
<p class="role">{t['role']}</p>
<p class="intro">{t['intro']}</p>
<nav class="socials" aria-label="{t['socials_label']}">
<a class="btn" href="{SOCIAL['instagram']}">{icon('instagram')}<span>Instagram</span></a>
<a class="btn" href="{SOCIAL['facebook']}">{icon('facebook')}<span>Facebook</span></a>
<a class="btn" href="{SOCIAL['tiktok']}">{icon('tiktok')}<span>TikTok</span></a>
</nav>
<a class="btn btn-solid hero-cta" href="#contactos">{t['contact_cta']}</a>
</header>
<main>
<section aria-labelledby="projetos">
<h2 class="section-title" id="projetos">{t['projects_title']}</h2>
<p class="section-lead">{t['projects_lead']}</p>
<div class="grid">
{cards}
</div>
</section>
<section class="contacts" id="contactos" aria-labelledby="falar">
<h2 id="falar">{t['contact_title']}</h2>
<p>{t['contact_text']}</p>
<div class="contact-actions">
<a class="btn btn-solid" href="https://wa.me/{PHONE.lstrip('+')}">{icon('whatsapp')}<span>WhatsApp</span></a>
<a class="btn" href="tel:{PHONE}">{icon('phone')}<span>{t['call']}</span></a>
<a class="btn" href="mailto:{EMAIL}">{icon('mail')}<span>{t['email']}</span></a>
</div>
</section>
</main>
<footer>© 2026 {t['footer']}</footer>
</div>
</body>
</html>
"""


if __name__ == "__main__":
    here = Path(__file__).parent
    for t in (PT, FR):
        (here / t["file"]).write_text(page(t), encoding="utf-8")
        print("escrito", t["file"])
