"""Build a clinic concept preview from the Nellis template.

Usage: python3 tools/make_preview.py  (renders every clinic in CLINICS)
Only use facts taken from the clinic's own public site or Google listing.
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "previews/nellis/index.html").read_text()

CLINICS = {
  "groves": dict(
    name="Groves Family &amp; Cosmetic Dentistry", short="Groves",
    sub="Dr. John Groves, DDS · Tulsa, OK", official="http://www.southtulsafamilydentistry.com/", official_label="southtulsafamilydentistry.com",
    phone="(918) 299-7474", tel="+19182997474",
    street="9119 S. Toledo Ave.", city="Tulsa, OK 74137", maps="9119+S+Toledo+Ave+Tulsa+OK+74137",
    rating="5.0", reviews="297",
    palette=("#F3F2EE", "#FFFFFB", "#152033", "#4E5869", "#14294A", "#1C3660", "#ECE7DC", "#B8C0CE", "#C4572F", "#F08A5D", "#DCD6C9"),
    eyebrow="Cosmetic &amp; family dentist in South Tulsa",
    h1="Gentle care, <em>built on word of mouth.</em>",
    lead="When you visit, you are our top priority. The whole team is dedicated to personalized, gentle care, and most new patients come recommended by friends and family.",
    nav_doc="Meet Dr. Groves", doc_eyebrow="Meet your dentist", doc_name="Dr. John Groves, DDS", portrait="Dr. Groves's photo goes here",
    doc_p="Dr. Groves provides cosmetic and family dentistry in South Tulsa. The practice has grown the best way there is: patients referring their friends and loved ones.",
    facts=[("Practice", "Cosmetic &amp; family dentistry"), ("Location", "9119 S. Toledo Ave., South Tulsa"),
           ("Grown by", "Word-of-mouth referrals from patients"), ("First visit", "Exam, X-rays and a personal consultation")],
    svc=(["Exams", "X-rays", "Cleanings", "Fillings", "Root canal therapy", "Extractions"],
         ["Porcelain veneers", "Whitening", "Porcelain crowns"],
         ["Dental implants", "Fixed bridges", "Dentures", "Partial dentures"]),
    hours=[("Office hours", "Call (918) 299-7474")],
    notes=["Secure HTTPS, so browsers stop showing the “Not secure” warning the current site gets.",
           "Google search description shows the right dentist (it currently names Dr. Douglas Hill).",
           "Booking and calling are one tap away on every screen, including a sticky bar on phones.",
           "Office hours clearly shown, and spelling errors on the current homepage fixed.",
           "One consistent domain for the website and email."],
  ),
  "cherry-street": dict(
    name="Cherry Street Family Dentistry", short="Cherry Street",
    sub="Dr. David E. Jump, DDS · Tulsa, OK", official="http://www.cherrystreetdentistry.com/", official_label="cherrystreetdentistry.com",
    phone="(918) 742-2888", tel="+19187422888",
    street="2105 E. 15th St.", city="Tulsa, OK 74104", maps="2105+E+15th+St+Tulsa+OK+74104",
    rating="4.9", reviews="114",
    palette=("#F6F1EC", "#FFFCF9", "#2A1820", "#5E4A52", "#3A1726", "#4D2033", "#F0E4DE", "#CDB7BF", "#B5304A", "#F07A8C", "#E3D6CF"),
    eyebrow="Family dentist on Cherry Street, Tulsa",
    h1="Your best smile, <em>right on Cherry Street.</em>",
    lead="Dr. David E. Jump and his dedicated team are committed to optimal oral health, and to helping every patient achieve their best smile.",
    nav_doc="Meet Dr. Jump", doc_eyebrow="Meet your dentist", doc_name="Dr. David E. Jump, DDS", portrait="Dr. Jump's photo goes here",
    doc_p="Cherry Street Family Dentistry is home to Dr. Jump and his team: a Tulsa practice offering family, cosmetic and emergency dental care under one roof.",
    facts=[("Practice", "Family &amp; cosmetic dentistry"), ("Location", "2105 E. 15th St., Cherry Street district"),
           ("Emergencies", "Emergency dental care available"), ("Reminders", "Appointment reminders by text")],
    svc=(["Exams &amp; cleanings", "Emergency dentistry", "Extractions", "Root canal therapy"],
         ["Veneers", "Crowns", "Bridges", "Dental bonding"],
         ["Dental implants", "Complete dentures", "Partial dentures"]),
    hours=[("Office hours", "Call (918) 742-2888")],
    notes=["Secure HTTPS, so browsers stop showing the “Not secure” warning the current site gets.",
           "One address for the practice (cherrystreetfamilydentistry.com currently redirects to a different domain).",
           "Office hours shown on the homepage.",
           "Online appointment requests, plus one-tap calling on phones.",
           "Services grouped so patients find what they need in seconds."],
  ),
  "lewis-park": dict(
    name="Lewis Park Dental", short="Lewis Park",
    sub="Family dentistry · Tulsa, OK", official="https://lewisparkdental.com/", official_label="lewisparkdental.com",
    phone="(918) 742-1987", tel="+19187421987",
    street="5319 S. Lewis Ave., Suite 222", city="Tulsa, OK 74105", maps="5319+S+Lewis+Ave+Suite+222+Tulsa+OK+74105",
    rating="5.0", reviews="132",
    palette=("#EFF3F2", "#FCFEFD", "#10252B", "#47595D", "#0E4552", "#135767", "#E3ECEA", "#AFC7CB", "#B9821F", "#EBB959", "#D3DEDB"),
    eyebrow="Family dentistry in Tulsa since 1973",
    h1="Families first, <em>since 1973.</em>",
    lead="For more than forty years, our team has cared for generations of Tulsans, from the youngest patients all the way to senior dental health.",
    nav_doc="Meet the dentists", doc_eyebrow="Meet your dentists", doc_name="Dr. Kathryn Henry &amp; Dr. Justin M. Young", portrait="Team photo goes here",
    doc_p="Two dentists, one family practice. Lewis Park Dental has looked after Tulsa families for generations, with comfortable, convenient visits for every age.",
    facts=[("Dr. Henry", "Texas Christian University · Baylor College of Dentistry (2001)"),
           ("Honors", "Pierre Fauchard Academy · International College of Dentists · American College of Dentists"),
           ("Dr. Young", "University of Oklahoma · OU College of Dentistry"),
           ("Members", "American Dental Association · Oklahoma Dental Association")],
    svc=(["Cleanings", "Deep cleanings", "Fillings", "Root canal therapy"],
         ["Veneers", "Whitening", "Crowns"],
         ["Implants", "Partial dentures", "Full dentures"]),
    hours=[("Office hours", "Call (918) 742-1987")],
    notes=["Pinch-to-zoom is allowed (the current site blocks it on phones, which hurts accessibility).",
           "Office hours shown on the homepage.",
           "Online appointment requests, plus one-tap calling on every screen.",
           "A real page title for Google (the current homepage is titled “main page”).",
           "Clean search settings (the current site sends conflicting “noindex” signals)."],
  ),
  "wagner": dict(
    name="Wagner Family &amp; Cosmetic Dentistry", short="Wagner",
    sub="Dr. Scott W. Wagner, DDS · Tulsa, OK", official="https://www.scottwagnerdds.com/", official_label="scottwagnerdds.com",
    phone="(918) 622-3915", tel="+19186223915",
    street="9035 E. 62nd St.", city="Tulsa, OK 74133", maps="9035+E+62nd+St+Tulsa+OK+74133",
    rating="4.9", reviews="296",
    palette=("#F2F2EF", "#FFFFFD", "#1A1D24", "#525866", "#22303F", "#2E4054", "#E8E6DF", "#B9C0CA", "#2F7D6D", "#6FD0B8", "#DAD8D0"),
    eyebrow="Family &amp; cosmetic dentist in South Tulsa",
    h1="Healthy smiles, <em>affordable care.</em>",
    lead="Our goal is to help every patient achieve and keep long-term dental health and an attractive smile, at an affordable rate.",
    nav_doc="Meet Dr. Wagner", doc_eyebrow="Meet your dentist", doc_name="Dr. Scott W. Wagner, DDS", portrait="Dr. Wagner's photo goes here",
    doc_p="Dr. Wagner has cared for Tulsa smiles for more than 22 years, from preventive visits and emergencies to Invisalign and complete smile makeovers.",
    facts=[("Education", "University of Oklahoma College of Dentistry, 1997"), ("Experience", "More than 22 years in practice"),
           ("Member", "American Dental Association · Oklahoma Dental Association"), ("Also member of", "Tulsa County Dental Association")],
    svc=(["Preventive care", "Sealants &amp; fluoride", "Tooth-colored fillings", "Periodontal treatment", "Extractions", "Emergency visits"],
         ["Invisalign", "Six Month Smiles", "Porcelain veneers", "Lumineers", "Whitening", "Smile makeovers"],
         ["Dental implants", "Crowns &amp; bridges", "Root canal therapy", "Second opinions"]),
    hours=[("Mon – Tue", "8:00 am – 5:00 pm"), ("Wed – Thu", "7:30 am – 3:00 pm"), ("Friday", "8:30 am – 12:30 pm"), ("Sat – Sun", "Closed")],
    notes=["No error messages: the contact and newsletter boxes on the current homepage display “Error!”.",
           "A design made for your practice, not a shared template used by many other dental sites.",
           "Booking and calling are one tap away on every screen, including a sticky bar on phones.",
           "Your full weekly hours and services visible at a glance.",
           "Invisalign and smile makeovers given their own space, where cosmetic patients look first."],
  ),
  "gregg-smith": dict(
    name="Gregg A. Smith, DDS", short="Gregg Smith",
    sub="General &amp; cosmetic dentistry · Tulsa, OK", official="https://www.greggsmithdds.com/", official_label="greggsmithdds.com",
    phone="(918) 747-0850", tel="+19187470850",
    street="3912 E. 31st St.", city="Tulsa, OK 74135", maps="3912+E+31st+St+Tulsa+OK+74135",
    rating="4.9", reviews="484",
    palette=("#F5F3EF", "#FFFEFB", "#1B1B1F", "#55555E", "#2B2E4A", "#3A3E62", "#ECE8E0", "#BDBED0", "#C08A2E", "#F0C46A", "#DEDAD1"),
    eyebrow="Tulsa family dentistry since 1952",
    h1="Healthy mouth, <em>happy life.</em>",
    lead="We take great pride in creating and recapturing beautiful, healthy smiles, for Tulsa families since 1952.",
    nav_doc="Meet Dr. Smith", doc_eyebrow="Meet your dentist", doc_name="Dr. Gregg A. Smith, DDS", portrait="Dr. Smith's photo goes here",
    doc_p="A Tulsa practice founded in 1952. Dr. Gregg Smith grew up in Tulsa and studied at the University of Oklahoma, and today helps patients keep their smiles healthy for life.",
    facts=[("Founded", "1952, in Tulsa"), ("Roots", "Nathan Hale High School · University of Oklahoma"),
           ("Online booking", "Request a visit any time of day"), ("Location", "3912 E. 31st St., Tulsa")],
    svc=(["Exams &amp; cleanings", "Fillings", "General dentistry"], ["Teeth whitening"], ["Dental implants"]),
    hours=[("Mon – Thu", "7:30 am – 4:30 pm"), ("Friday", "7:30 am – 12:00 pm (two Fridays a month)"), ("Sat – Sun", "Closed")],
    notes=["No error messages: the contact and newsletter boxes on the current homepage display “Error!”.",
           "Friday hours corrected (the current site lists them as “7:30 pm-12:00 pm”).",
           "A design made for your practice, not a shared template used by many other dental sites.",
           "Booking and calling are one tap away on every screen, including a sticky bar on phones.",
           "Your 70+ year history front and center, a trust signal few competitors can match."],
  ),
}

def render(slug, c):
    h = TEMPLATE
    old_pal = ["#F4F1EA", "#FFFDF8", "#16231D", "#4D5B53", "#173B2F", "#1F4A3B", "#EFE9DC", "#BFC9C1", "#B9661A", "#F0A85A", "#DDD6C7"]
    for o, n in zip(old_pal, c["palette"]):
        h = h.replace(o, n)
    nm = c["name"]
    rep = {
        "Concept preview · Nellis Family Dentistry redesign": f"Concept preview · {nm} redesign",
        'not</strong> the official website of Nellis Family Dentistry.': f'not</strong> the official website of {nm}.',
        'href="https://nellisfamilydentistry.com/" rel="nofollow">nellisfamilydentistry.com</a>': f'href="{c["official"]}" rel="nofollow">{c["official_label"]}</a>',
        "<b>Nellis Family Dentistry</b><span>Dr. Nicole A. Nellis, DDS · Tulsa, OK</span>": f"<b>{nm}</b><span>{c['sub']}</span>",
        "Meet Dr. Nellis</a>": f"{c['nav_doc']}</a>",
        "+19185186305": c["tel"], "(918) 518-6305": c["phone"],
        "9314+S+Delaware+Ave+Tulsa+OK+74137": c["maps"], "<span>9314 S. Delaware Ave.</span>": f"<span>{c['street']}</span>",
        "Family dentist in South Tulsa": c["eyebrow"],
        "Our patients are <em>family.</em>": c["h1"],
        "<b>5.0</b> on Google · 188 reviews": f"<b>{c['rating']}</b> on Google · {c['reviews']} reviews",
        "Meet your dentist</span>": f"{c['doc_eyebrow']}</span>",
        "Dr. Nellis's photo goes here": c["portrait"],
        "<h2>Dr. Nicole A. Nellis, DDS</h2>": f"<h2>{c['doc_name']}</h2>",
        "Dr. Nellis explains what she found and your options": "Your dentist explains what they found and your options",
        "<p><b>Nellis Family Dentistry</b><br>9314 S. Delaware Ave.<br>Tulsa, OK 74137</p>": f"<p><b>{nm}</b><br>{c['street']}<br>{c['city']}</p>",
        "free, no-obligation preview for Dr. Nellis.": f"free, no-obligation preview for {nm}.",
        "Not the official website of Nellis Family Dentistry": f"Not the official website of {nm}",
    }
    for o, n in rep.items():
        assert o in h, (slug, o)
        h = h.replace(o, n)
    h = re.sub(r'<p class="lead">.*?</p>', f'<p class="lead">{c["lead"]}</p>', h, count=1, flags=re.S)
    h = re.sub(r'(<h2>' + re.escape(c["doc_name"]) + r'</h2>\n\s*)<p>.*?</p>', lambda m: m.group(1) + f'<p>{c["doc_p"]}</p>', h, count=1, flags=re.S)
    facts = "\n".join(f'        <div class="fact"><b>{b}</b><span>{s}</span></div>' for b, s in c["facts"])
    h = re.sub(r'(<div class="facts">\n)(?:\s*<div class="fact">.*?</div>\n)+', lambda m: m.group(1) + facts + "\n", h, count=1)
    lists = iter(c["svc"])
    h = re.sub(r'<ul><li>.*?</ul>', lambda m: "<ul>" + "".join(f"<li>{x}</li>" for x in next(lists)) + "</ul>", h, count=3)
    hours = "\n".join(f"        <dt>{d}</dt><dd>{v}</dd>" for d, v in c["hours"])
    h = re.sub(r'(<dl class="hours">\n)(?:\s*<dt>.*?</dd>\n)+', lambda m: m.group(1) + hours + "\n", h, count=1)
    notes = "\n".join(f"        <li>{x}</li>" for x in c["notes"])
    h = re.sub(r'(<div class="notes reveal">.*?<ol>\n)(?:\s*<li>.*?</li>\n)+', lambda m: m.group(1) + notes + "\n", h, count=1, flags=re.S)
    leftover = [w for w in ("Nellis", "518-6305", "Delaware") if w in h]
    assert not leftover, (slug, leftover)
    out = ROOT / "previews" / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(h)
    print("built", out.relative_to(ROOT))

if __name__ == "__main__":
    for slug, c in CLINICS.items():
        render(slug, c)
