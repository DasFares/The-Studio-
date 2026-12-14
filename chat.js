/* Smileframe Studio – site chat assistant (FAQ bot, no backend, no API cost) */
(function () {
  var EMAIL = "faresdjebari@smileframestudio.com";
  var IG = "https://instagram.com/smile_framestudio";
  var MAIL = "mailto:" + EMAIL + "?subject=Free%20website%20preview";

  var A = {
    hello: "Hi! I'm the Smileframe assistant. Ask me about pricing, how the free preview works, timelines, or anything else.",
    price: "Our prices are fixed:<br>• <b>Landing page</b>: $600 one-time<br>• <b>Practice website</b> (up to 5 pages): $1,200 one-time<br>• <b>Care plan</b> (hosting, SSL, edits, backups): $99/month, optional<br>No long contracts. <a href='#pricing'>See pricing</a>",
    preview: "It's free and there's no risk. Send us your practice name and city, we build a private preview of your new homepage and email you the link. You only pay if you love it. <a href='" + MAIL + "'>Request a preview</a>",
    process: "4 steps:<br>1. We study your practice (no forms)<br>2. We send a private preview<br>3. We finish it together, with 2 rounds of changes<br>4. We launch on your domain and look after it",
    time: "The preview usually takes a few days. Most sites go live within 2 weeks of your approval.",
    own: "You own everything: your domain, your content and your code.",
    booking: "Yes. Every site has clear Book and Call buttons, and the Practice website plan includes online booking integration with the system you already use.",
    seo: "Every site includes a basic SEO setup, fast loading, a mobile-first layout and a link from your Google listing, so patients find you.",
    where: "We work with clients worldwide, all online by email, Instagram or WhatsApp. No calls or visits needed.",
    other: "Not a dental practice? No problem, we build sites for other businesses too. Tell us what you need: <a href='" + MAIL + "'>email us</a> or <a href='" + IG + "' target='_blank' rel='noopener'>DM us on Instagram</a>.",
    human: "You can reach Fares directly, who builds your site:<br>• Email: <a href='" + MAIL + "'>" + EMAIL + "</a><br>• Instagram: <a href='" + IG + "' target='_blank' rel='noopener'>@smile_framestudio</a><br>We usually reply within 24 hours.",
    fallback: "Good question! I can't answer that one myself. Please write to us and you'll get a personal reply within 24 hours: <a href='" + MAIL + "'>email</a> or <a href='" + IG + "' target='_blank' rel='noopener'>Instagram</a>."
  };

  var RULES = [
    ["price", /pric|cost|how much|\$|fee|budget|cheap|expens|tarif|prix|combien|pay|payment/i],
    ["preview", /preview|free|demo|sample|try|aperçu|gratuit|essai/i],
    ["time", /how long|time|fast|quick|when|week|day|deadline|délai|temps/i],
    ["process", /process|how (does|do) it work|step|work with you|étape/i],
    ["own", /own|domain|code|content|hosting|propri/i],
    ["booking", /book|appoint|calendar|schedul|rendez|réserv/i],
    ["seo", /seo|google|rank|search|mobile|speed/i],
    ["where", /where|country|located|remote|europe|usa|uk|algeria|location/i],
    ["other", /restaurant|cafe|shop|store|business|not (a )?dent|other/i],
    ["human", /human|person|talk|contact|email|call|phone|whatsapp|instagram|fares|reach/i],
    ["hello", /^(hi|hello|hey|salut|bonjour|salam)\b/i]
  ];

  var CHIPS = [["Pricing", "price"], ["Free preview", "preview"], ["How it works", "process"], ["Timeline", "time"], ["Talk to a human", "human"]];

  var css = "#sfc-btn{position:fixed;right:20px;bottom:20px;z-index:90;width:58px;height:58px;border-radius:50%;border:0;cursor:pointer;background:#7CF0C8;color:#06140F;box-shadow:0 14px 34px -10px rgba(124,240,200,.55);display:grid;place-items:center;transition:transform .2s}" +
    "#sfc-btn:hover{transform:scale(1.06)}#sfc-btn svg{width:26px;height:26px}" +
    "#sfc{position:fixed;right:20px;bottom:90px;z-index:90;width:min(370px,calc(100vw - 32px));height:min(540px,calc(100svh - 120px));background:#101318;border-radius:22px;box-shadow:inset 0 0 0 1px rgba(236,239,244,.16),0 40px 90px -30px rgba(0,0,0,.9);display:none;flex-direction:column;overflow:hidden;font-family:Geist,system-ui,sans-serif;color:#ECEFF4}" +
    "#sfc.open{display:flex}" +
    "#sfc header{display:flex;align-items:center;gap:10px;padding:14px 16px;border-bottom:1px solid rgba(236,239,244,.09)}" +
    "#sfc header i{width:9px;height:9px;border-radius:50%;background:#7CF0C8;box-shadow:0 0 10px #7CF0C8}" +
    "#sfc header b{font-size:.95rem;font-weight:600}#sfc header span{font-size:.75rem;color:#9BA4B4;display:block}" +
    "#sfc header button{margin-left:auto;background:none;border:0;color:#9BA4B4;font-size:1.3rem;cursor:pointer;line-height:1}" +
    "#sfc-log{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px;font-size:.92rem;line-height:1.5}" +
    ".sfc-m{max-width:86%;padding:10px 13px;border-radius:16px;background:#181D24}" +
    ".sfc-m a{color:#7CF0C8}.sfc-u{align-self:flex-end;background:#7CF0C8;color:#06140F}" +
    "#sfc-chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 16px 10px}" +
    "#sfc-chips button{font:inherit;font-size:.78rem;padding:6px 11px;border-radius:999px;border:0;cursor:pointer;background:transparent;color:#ECEFF4;box-shadow:inset 0 0 0 1px rgba(236,239,244,.16)}" +
    "#sfc-chips button:hover{box-shadow:inset 0 0 0 1px #7CF0C8;color:#7CF0C8}" +
    "#sfc form{display:flex;gap:8px;padding:12px;border-top:1px solid rgba(236,239,244,.09)}" +
    "#sfc input{flex:1;font:inherit;font-size:.92rem;padding:10px 14px;border-radius:999px;border:0;background:#181D24;color:#ECEFF4;outline:none}" +
    "#sfc input:focus{box-shadow:inset 0 0 0 1px #7CF0C8}" +
    "#sfc form button{border:0;border-radius:999px;padding:0 16px;font:inherit;font-weight:600;cursor:pointer;background:#7CF0C8;color:#06140F}";

  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  var btn = document.createElement("button");
  btn.id = "sfc-btn"; btn.setAttribute("aria-label", "Open chat");
  btn.innerHTML = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z'/></svg>";

  var box = document.createElement("div");
  box.id = "sfc"; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "Chat with Smileframe Studio");
  box.innerHTML = "<header><i></i><div><b>Smileframe assistant</b><span>Usually replies instantly</span></div><button aria-label='Close chat'>×</button></header>" +
    "<div id='sfc-log' aria-live='polite'></div><div id='sfc-chips'></div>" +
    "<form><input placeholder='Type your question…' aria-label='Your message' maxlength='300'><button>Send</button></form>";

  document.body.appendChild(btn); document.body.appendChild(box);

  var log = box.querySelector("#sfc-log"), chips = box.querySelector("#sfc-chips"), input = box.querySelector("input");

  function add(html, user) {
    var m = document.createElement("div");
    m.className = "sfc-m" + (user ? " sfc-u" : "");
    if (user) m.textContent = html; else m.innerHTML = html;
    log.appendChild(m); log.scrollTop = log.scrollHeight;
  }
  function reply(key) { setTimeout(function () { add(A[key] || A.fallback); }, 350); }
  function match(t) { for (var i = 0; i < RULES.length; i++) if (RULES[i][1].test(t)) return RULES[i][0]; return "fallback"; }

  CHIPS.forEach(function (c) {
    var b = document.createElement("button"); b.type = "button"; b.textContent = c[0];
    b.onclick = function () { add(c[0], true); reply(c[1]); };
    chips.appendChild(b);
  });

  var started = false;
  function toggle(open) {
    box.classList.toggle("open", open);
    btn.setAttribute("aria-label", open ? "Close chat" : "Open chat");
    if (open && !started) { started = true; add(A.hello); }
    if (open) input.focus();
  }
  btn.onclick = function () { toggle(!box.classList.contains("open")); };
  box.querySelector("header button").onclick = function () { toggle(false); };
  box.querySelector("form").onsubmit = function (e) {
    e.preventDefault(); var t = input.value.trim(); if (!t) return;
    add(t, true); input.value = ""; reply(match(t));
  };
})();
