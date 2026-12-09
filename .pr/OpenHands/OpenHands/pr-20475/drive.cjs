const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  await p.addInitScript(() => { localStorage.setItem('openhands-color-theme', 'paper'); localStorage.setItem('analytics-consent','false'); localStorage.setItem('openhands-telemetry-consent','denied'); localStorage.setItem('openhands-telemetry-first-use','true'); localStorage.setItem('openhands-onboarded','1'); localStorage.setItem('openhands-backends', JSON.stringify([{id:'local',name:'Local',host:'http://127.0.0.1:3001',apiKey:'',kind:'local'}])); localStorage.setItem('openhands-active-backend', JSON.stringify({backendId:'local'})); });
  const calls = [];
  p.on('request', r => { const u = new URL(r.url()); if (u.pathname.startsWith('/api/projects')) calls.push(r.method() + ' ' + decodeURIComponent(u.pathname).replace(/aa000000-0000-4000-8000-000000000001/,'{id}')); });
  const consent = async () => {
    const btn = p.getByRole('button', { name: 'Confirm preferences' });
    try { await btn.waitFor({ timeout: 4000 }); await p.getByRole('checkbox').uncheck(); await btn.click(); await btn.waitFor({ state: 'hidden' }); } catch {}
  };
  await p.goto('http://127.0.0.1:3001/projects'); await consent(); await p.waitForTimeout(2500);
  await p.screenshot({ path: out + '/projects-list.png' });
  await p.goto('http://127.0.0.1:3001/projects/aa000000-0000-4000-8000-000000000001');
  await p.waitForTimeout(3000); await consent();
  console.log(p.url());
  await p.screenshot({ path: out + '/project-board.png' });
  // Resolve README (POST .../resolve), then reopen it (POST .../reopen).
  const readme = p.getByTestId('project-card').filter({ hasText: 'README' });
  await readme.getByTestId('project-card-resolve').click();
  await p.waitForTimeout(2000);
  await p.screenshot({ path: out + '/project-resolved.png' });
  await p.getByTestId('project-card').filter({ hasText: 'README' }).getByTestId('project-card-resolve').click();
  await p.waitForTimeout(2000);
  // Preview a file (GET artifact as text) and a memory file (GET memory/<name>).
  await p.getByTestId('project-file').first().getByRole('button').first().click();
  await p.getByTestId('project-file-preview').first().waitFor();
  await p.getByTestId('project-memory-file').first().getByRole('button').first().click();
  await p.getByTestId('project-memory-preview').first().waitFor();
  await p.waitForTimeout(1000);
  await p.getByTestId('project-files').scrollIntoViewIfNeeded();
  await p.screenshot({ path: out + '/project-files-memory.png' });
  console.log([...new Set(calls)].join('\n'));
  await b.close();
})();
