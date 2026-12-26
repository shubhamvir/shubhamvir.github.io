// Dumps the site's data files to JSON so the Python build and validator can read them.
// The .js files under afraid-ai/ are the single source of truth for the whole kit.
global.window = {};
var p = __dirname + '/../afraid-ai/';
['architecture-data.js','asset-data.js','risk-data.js','controls-data.js','audit-data.js','checklist-data.js']
  .forEach(function (f) { require(p + f); });
process.stdout.write(JSON.stringify({
  ARCH: window.ARCH, ASSETS: window.ASSETS, ASSETMETA: window.ASSETMETA,
  DEPTS: window.DEPTS, RISKS: window.RISKS, RISKMETA: window.RISKMETA,
  CONTROLS: window.CONTROLS, POLICIES: window.POLICIES, THEMES: window.THEMES, SOAMETA: window.SOAMETA,
  FINDINGS: window.FINDINGS, PROGRAMME: window.PROGRAMME, LIFECYCLE: window.LIFECYCLE,
  AUDITSTATS: window.AUDITSTATS, CHECKLIST: window.CHECKLIST
}, null, 1));
