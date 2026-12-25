 :root {
  --bg: #090812; --panel: #11101d; --panel2: #151326; --text: #f4f1ff;
  --muted: #a5a0b9; --purple: #a78bfa; --pink: #e879f9; --line: rgba(190,170,255,.16);
  --mono: "DM Mono", monospace; --sans: "Space Grotesk", sans-serif;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; scroll-padding-top: 90px; }
body { background: var(--bg); color: var(--text); font-family: var(--sans); line-height: 1.65; overflow-x: hidden; }
body::before { content:""; position:fixed; inset:0; pointer-events:none; z-index:-1; background: radial-gradient(ellipse at 75% 12%,rgba(111,65,190,.14),transparent 38%), radial-gradient(ellipse at 10% 60%,rgba(76,39,130,.10),transparent 35%); }
a { color:inherit; text-decoration:none; }
.noise { position:fixed; inset:0; pointer-events:none; z-index:10; opacity:.035; background-image:url("data:image/svg+xml,%3Csvg viewBox='0 0 180 180' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.6'/%3E%3C/svg%3E"); }
.section-wrap { width:min(1120px, calc(100% - 64px)); margin-inline:auto; }
.site-header { height:84px; width:min(1240px,calc(100% - 64px)); margin:auto; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line); position:relative; z-index:20; }
.logo { font-size:30px; font-weight:700; letter-spacing:-3px; }.logo span { color:var(--pink); }
.nav-links { display:flex; align-items:center; gap:34px; font-size:13px; color:#c9c3da; }.nav-links a:hover,.text-link:hover { color:var(--pink); }
.nav-contact { border:1px solid var(--line); padding:9px 15px; border-radius:5px; }.nav-contact span { color:var(--pink); margin-left:8px; }
.menu-toggle { display:none; color:white; background:none; border:0; font-size:24px; }
.hero { min-height:660px; display:grid; grid-template-columns:1.08fr .92fr; align-items:center; position:relative; padding-top:40px; }
.eyebrow,.mono,.card-number,.project-type,.project-status { font-family:var(--mono); letter-spacing:1.3px; font-size:10px; color:var(--muted); }
.eyebrow { display:flex; align-items:center; gap:10px; }.status-dot { width:7px; height:7px; background:#a78bfa; border-radius:50%; box-shadow:0 0 12px #a78bfa; display:inline-block; }
.eyebrow-line { height:1px; width:38px; background:var(--line); }
.hero h1 { font-size:clamp(54px,7vw,88px); line-height:1.02; letter-spacing:-5px; margin:30px 0 24px; font-weight:600; }
.gradient-text { background:linear-gradient(100deg,#c4b5fd 10%,#a78bfa 48%,#e879f9 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.hero-intro { color:var(--muted); max-width:490px; font-size:16px; }.hero-intro strong { color:white; }
.hero-actions { display:flex; align-items:center; gap:28px; margin-top:34px; }.button { display:inline-flex; align-items:center; gap:28px; padding:13px 18px; border-radius:4px; font-size:13px; font-weight:600; transition:.2s; }.button-primary { background:linear-gradient(110deg,#8b5cf6,#a855f7); box-shadow:0 8px 30px rgba(139,92,246,.18); }.button-primary:hover { transform:translateY(-3px); box-shadow:0 12px 34px rgba(168,85,247,.3); }.button span { font-size:18px; }
.text-link { font-size:13px; color:#d8d2e8; }.text-link span { color:var(--pink); margin-left:8px; }
.hero-meta { display:flex; gap:25px; margin-top:76px; color:#8e89a2; font-size:11px; }.hero-meta i { display:inline-block; width:5px; height:5px; border-radius:50%; background:#a78bfa; margin:0 7px 1px 0; }.hero-meta .mono { font-size:9px; }
.hero-visual { height:430px; position:relative; display:grid; place-items:center; }.scan-ring { width:280px; height:280px; border:1px solid rgba(183,145,255,.55); border-radius:50%; display:grid; place-items:center; box-shadow:0 0 70px rgba(139,92,246,.14), inset 0 0 50px rgba(139,92,246,.08); position:relative; }.scan-ring::before,.scan-ring::after { content:""; position:absolute; border:1px dashed rgba(183,145,255,.35); border-radius:50%; }.scan-ring::before { inset:22px; }.scan-ring::after { inset:-17px; border-color:rgba(232,121,249,.25); }
.scan-core { width:130px; height:130px; border-radius:50%; background:radial-gradient(circle,rgba(167,139,250,.24),rgba(17,16,29,.8) 68%); display:flex; align-items:center; justify-content:center; gap:10px; box-shadow:0 0 45px rgba(167,139,250,.25); }.core-lock { font-size:53px; color:#d8c9ff; text-shadow:0 0 25px #a78bfa; transform:rotate(180deg); }.core-bracket { color:#e879f9; font-size:34px; }
.orbit { position:absolute; border:1px solid rgba(167,139,250,.12); border-radius:50%; transform:rotate(-25deg); }.orbit-one { width:410px;height:180px; }.orbit-two { width:360px;height:470px; transform:rotate(58deg); }.visual-label { position:absolute; font:9px var(--mono); letter-spacing:1px; color:#9d96b5; }.label-top { top:65px; right:0; }.label-top b { color:#c4b5fd; font-weight:400; margin-left:8px; }.label-bottom { bottom:55px; left:8px; }.label-bottom .mono { color:#e879f9; }.tiny-square { width:6px;height:6px;background:#a78bfa;display:inline-block;margin-right:8px; }.crosshair { position:absolute; color:#c4b5fd; opacity:.6; }.crosshair-a { top:100px;left:65px; }.crosshair-b { bottom:90px;right:65px; }.hero-side-note { position:absolute; right:-75px; bottom:130px; writing-mode:vertical-rl; font-size:8px; color:#716b85; }
.section-block { padding-top:110px; padding-bottom:30px; }.section-heading { display:flex; gap:22px; align-items:flex-start; margin-bottom:42px; }.section-index { font:11px var(--mono); color:var(--pink); padding-top:7px; }.section-heading .eyebrow { margin-bottom:8px; }.section-heading h2 { font-size:clamp(32px,4vw,46px); line-height:1.15; letter-spacing:-1.8px; }.about-grid { display:grid; grid-template-columns:1fr 1fr; gap:80px; padding-left:44px; }.about-lead { font-size:27px; line-height:1.35; max-width:410px; color:#e5def6; }.about-detail { color:var(--muted); font-size:14px; }.about-detail p+p { margin-top:18px; }.about-detail strong { color:#eee9ff; }.about-tags,.project-tags { display:flex; flex-wrap:wrap; gap:8px; margin-top:25px; }.about-tags span,.project-tags span { border:1px solid var(--line); color:#c5b9e2; padding:6px 10px; font:10px var(--mono); border-radius:3px; }
.section-subtitle { color:var(--muted); font-size:14px; max-width:600px; margin:-20px 0 30px 44px; }.skill-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:13px; margin-left:44px; }.skill-card { min-height:205px; background:linear-gradient(145deg,rgba(26,23,43,.9),rgba(15,14,25,.8)); border:1px solid var(--line); padding:22px; transition:.25s; }.skill-card:hover,.project-card:hover { border-color:rgba(192,160,255,.5); transform:translateY(-4px); }.card-number { font-size:9px; }.skill-icon { font-size:30px; color:#c4b5fd; margin:20px 0 8px; }.skill-card h3,.project-card h3,.journey-item h3 { font-size:17px; margin-bottom:7px; }.skill-card p,.project-card p,.journey-item p { color:var(--muted); font-size:12px; }
.project-list { margin-left:44px; display:grid; grid-template-columns:repeat(3,1fr); gap:13px; }.project-card { position:relative; min-height:280px; padding:23px; border:1px solid var(--line); background:linear-gradient(150deg,#171427,#100f1a); transition:.25s; }.project-top { display:flex; justify-content:space-between; align-items:center; }.project-type { font-size:9px; color:#b8a7dc; }.project-arrow { color:var(--pink); font-size:20px; }.project-card h3 { margin-top:40px; font-size:20px; }.project-card p { line-height:1.7; }.project-tags { margin-top:20px; gap:6px; }.project-tags span { font-size:9px; padding:4px 7px; }.project-status { position:absolute; bottom:20px; right:20px; font-size:8px; color:#bda8ff; }
.journey-line { margin-left:50px; border-left:1px solid rgba(167,139,250,.35); padding:0 0 0 30px; }.journey-item { display:grid; grid-template-columns:130px 1fr; gap:22px; position:relative; padding:0 0 34px; }.journey-marker { position:absolute; width:9px;height:9px;border-radius:50%;background:#a78bfa;box-shadow:0 0 14px #a78bfa;left:-35px;top:7px; }.journey-date { color:#d0bfff!important; font-size:9px!important; padding-top:4px; }
.contact { padding-top:100px; padding-bottom:90px; }.contact-panel { padding:65px; text-align:center; border:1px solid rgba(167,139,250,.28); background:radial-gradient(ellipse at 50% 0%,rgba(139,92,246,.16),transparent 65%),#11101d; }.contact-panel .eyebrow { justify-content:center; }.contact-panel h2 { font-size:clamp(42px,6vw,66px); line-height:1.05; letter-spacing:-3px; margin:22px 0 16px; }.contact-panel>p:not(.eyebrow) { color:var(--muted); font-size:14px; }.contact-panel .button { margin-top:28px; }
.site-footer { min-height:100px; border-top:1px solid var(--line); display:flex; justify-content:space-between; align-items:center; }.site-footer .mono,.back-top { font-size:9px; color:#827b99; }.back-top:hover { color:var(--pink); }
@media(max-width:850px) { .hero { grid-template-columns:1fr; padding-top:85px; }.hero-visual { height:350px; margin-top:20px; }.hero-side-note { display:none; }.skill-grid { grid-template-columns:repeat(2,1fr); }.project-list { grid-template-columns:1fr; }.project-card { min-height:230px; }.about-grid { gap:35px; } }
@media(max-width:600px) { .section-wrap,.site-header { width:calc(100% - 38px); }.site-header { height:70px; }.menu-toggle { display:block; }.nav-links { display:none; position:absolute; top:69px; left:0; right:0; padding:20px; background:#121020; border:1px solid var(--line); flex-direction:column; align-items:flex-start; gap:18px; }.nav-links.open { display:flex; }.hero { min-height:auto; padding-top:75px; }.hero h1 { font-size:57px; letter-spacing:-3px; }.hero-meta { flex-direction:column; gap:8px; margin-top:45px; }.hero-visual { transform:scale(.83); margin:-5px -25px 0; }.section-block { padding-top:75px; }.section-heading { gap:14px; margin-bottom:30px; }.section-heading h2 { font-size:34px; }.about-grid { grid-template-columns:1fr; padding-left:0; gap:22px; }.about-lead { font-size:23px; }.section-subtitle,.skill-grid,.project-list { margin-left:0; }.skill-grid { gap:9px; }.skill-card { padding:16px; min-height:190px; }.skill-card h3 { font-size:15px; }.journey-line { margin-left:12px; padding-left:25px; }.journey-item { grid-template-columns:1fr; gap:5px; }.journey-marker { left:-30px; }.contact { padding-top:75px; padding-bottom:65px; }.contact-panel { padding:45px 20px; }.contact-panel h2 { font-size:46px; }.site-footer { min-height:90px; }.site-footer .mono { display:none; } }


/* ==============================
   CERTIFICATIONS — SECTION 05
============================== */

.certificate-grid {
  margin-left: 44px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 13px;
}

.certificate-card {
  position: relative;
  min-height: 225px;
  padding: 25px;
  border: 1px solid var(--line);
  background: linear-gradient(150deg, #171427, #100f1a);
  transition: .25s;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.certificate-card:hover {
  border-color: rgba(192,160,255,.5);
  transform: translateY(-4px);
  box-shadow: 0 12px 30px rgba(139,92,246,.10);
}

.certificate-top {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.certificate-icon {
  color: var(--pink);
  font-size: 22px;
}

.certificate-card h3 {
  font-size: 21px;
  margin-top: 35px;
  margin-bottom: 8px;
  color: var(--text);
}

.certificate-card p {
  color: var(--muted);
  font-size: 12px;
  line-height: 1.7;
}

.certificate-link {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  margin-top: auto;
  padding-top: 22px;
  color: #c4b5fd;
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: .5px;
  transition: .2s;
}

.certificate-link span {
  color: var(--pink);
  font-size: 16px;
}

.certificate-link:hover {
  color: var(--pink);
  text-shadow: 0 0 12px rgba(232,121,249,.4);
}

/* MOBILE RESPONSIVENESS */

@media(max-width:850px) {
  .certificate-grid {
    grid-template-columns: 1fr;
  }
}

@media(max-width:600px) {
  .certificate-grid {
    margin-left: 0;
    gap: 12px;
  }

  .certificate-card {
    min-height: 210px;
    padding: 20px;
  }
}
.contact {
  text-align: center;
}

.contact h2 {
  font-size: clamp(32px, 4vw, 56px);
  margin: 10px 0 16px;
}

.contact-card {
  max-width: 560px;
  margin: 30px auto 0;
  padding: 28px 20px;
  border: 1px solid var(--line);
  background: linear-gradient(150deg, #171427, #100f1a);
  line-height: 2.2;
  overflow-wrap: anywhere;
}

.contact-card a {
  color: #c4b5fd;
}

.contact-card a:hover {
  color: var(--pink);
}
.contact-card {
  text-align: left;
}

.contact-card p {
  display: grid;
  grid-template-columns: 100px 1fr;
  column-gap: 12px;
  margin: 0;
  padding-left: 20px;
}
```css
/* CONTACT SECTION */

.contact-section {
    padding: 80px 20px;
    background: #0b0713;
    color: #ffffff;
    text-align: center;
}

.contact-container {
    max-width: 650px;
    margin: auto;
}

.contact-section h2 {
    font-size: 2.5rem;
    color: #b57aff;
    margin-bottom: 15px;
}

.contact-section p {
    color: #c5b8d8;
    margin-bottom: 35px;
}

.contact-section form {
    display: flex;
    flex-direction: column;
    gap: 20px;
    text-align: left;
}

.form-group {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.form-group label {
    color: #d8c6f5;
}

.form-group input,
.form-group textarea {
    padding: 14px;
    border: 1px solid #59358a;
    border-radius: 8px;
    background: #171020;
    color: white;
    font-size: 15px;
    outline: none;
}

.form-group input:focus,
.form-group textarea:focus {
    border-color: #b57aff;
    box-shadow: 0 0 8px #8b4dca;
}

.form-group textarea {
    min-height: 140px;
    resize: vertical;
}

.contact-section button {
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #914be8;
    color: white;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
    transition: 0.3s;
}

.contact-section button:hover {
    background: #b57aff;
    transform: translateY(-2px);
}

.flash-message {
    padding: 12px;
    margin-bottom: 15px;
    border-radius: 8px;
}

.flash-message.success {
    background: #153d2a;
    color: #8dffb4;
}

.flash-message.error {
    background: #491c2b;
    color: #ff9cae;
}
```
