// Prints the four wiring sheets of a folder to wiring-diagrams.pdf, A3 landscape, one per page.
// Run (needs Playwright with Chromium): node scripts/wiring_pdf.js docs/wiring
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const dir = process.argv[2] || 'docs/wiring';
  const sheets = fs.readdirSync(dir).filter(f => /^sheet-\d.*\.svg$/.test(f)).sort();
  const pages = sheets.map(f => `<div>${fs.readFileSync(path.join(dir, f), 'utf8')}</div>`).join('');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(`<style>@page{size:420mm 297mm;margin:0}body{margin:0}
    div{width:420mm;height:296mm;display:flex;align-items:center;justify-content:center;break-after:page}
    div:last-child{break-after:auto}svg{width:auto;height:290mm}</style>${pages}`);
  await page.pdf({ path: path.join(dir, 'wiring-diagrams.pdf'), preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
