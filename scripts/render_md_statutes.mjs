// Maryland : le site officiel (mgaleg.maryland.gov) charge le texte en JavaScript, sans contrôle anti-robot.
// Rendu headless : node scripts/render_md_statutes.mjs > /tmp/md.json (playwright requis), puis
// MD_RENDERED=/tmp/md.json python3 scripts/archive_laws.py us2 (feuille MD).
import { chromium } from 'playwright';
const b = await chromium.launch(); const p = await b.newPage({ userAgent: 'Mutua law archiver (contact azdak-qc@proton.me)' });
const out = {};
for (let i = 1; i <= 60; i++) {
  const s = `5-5${String(i).padStart(2, '0')}`;
  const r = await p.goto(`https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gca&section=${s}&enactments=false`, { waitUntil: 'networkidle' });
  const t = await p.locator('#StatuteText, .statute-text, main').first().innerText().catch(() => '');
  out[s] = { status: r.status(), t };
}
console.log(JSON.stringify(out));
await b.close();
