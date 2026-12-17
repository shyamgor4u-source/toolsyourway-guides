import fs from 'node:fs/promises';import path from 'node:path';import {createRequire} from 'node:module';import {pathToFileURL} from 'node:url';
const require=createRequire(import.meta.url);
const {chromium}=require(process.env.TYW_PLAYWRIGHT_MODULE || 'playwright');
const root=process.argv[2],out=path.join(root,'dashboard-studio/checks');let browser;const checks=[];
function check(name,ok,detail){checks.push({name,passed:!!ok,detail});if(!ok)throw Error(name);}
try{
 browser=await chromium.launch({headless:true,channel:'msedge'});const page=await browser.newPage({viewport:{width:1440,height:1100},acceptDownloads:true});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));await page.goto(pathToFileURL(path.join(root,'dashboard-studio/design-gallery/index.html')).href);
 check('30 concept cards initially rendered',await page.locator('.card').count()===30);
 for(const p of ['Power BI','Looker Studio','Excel']){await page.locator('[data-platform="'+p+'"]').click();check(p+' filter shows 10',await page.locator('.card').count()===10);}
 await page.locator('[data-platform="All"]').click();await page.locator('#search').fill('dark');check('Dark search returns control concepts',await page.locator('.card').count()===3);
 await page.locator('#search').fill('');await page.locator('#company').fill('Tools Your Way');check('Company preview changes SVG text',await page.locator('.card').first().locator('svg').textContent().then(s=>s.includes('TOOLS YOUR WAY')));
 await page.locator('.card').first().locator('[data-open]').first().click();check('Inspect concept opens modal',await page.locator('#detail').isVisible());await page.keyboard.press('Escape');check('Escape closes modal',!(await page.locator('#detail').isVisible()));
 await page.locator('#gallery [data-fav="PB-01"]').click();await page.locator('#favourites').click();check('Shortlisted filter shows one selected concept',await page.locator('.card').count()===1);
 const downloadWait=page.waitForEvent('download');await page.locator('#export').click();const download=await downloadWait;const saved=path.join(out,'actual-shortlist-test.json');await download.saveAs(saved);const exported=JSON.parse(await fs.readFile(saved,'utf8'));check('Export contains selection and does not imply approval',exported.selected.length===1&&exported.selected[0].id==='PB-01'&&exported.approvalStatus.includes('Shortlist only'));
 await page.locator('#reset').click();check('Reset clears selection and restores all cards',await page.locator('.card').count()===30 && await page.locator('#company').inputValue()==='');
 await page.locator('#logo').setInputFiles({name:'fictional-logo.png',mimeType:'image/png',buffer:Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/lMsAAAAASUVORK5CYII=','base64')});
 await page.waitForFunction(()=>window.TYWGallery.getState().logo===true);check('Local PNG logo appears in SVG preview',await page.locator('.card').first().locator('svg image').count()===1);
 await page.locator('#clearLogo').click();check('Remove logo restores placeholder',await page.locator('.card').first().locator('svg image').count()===0);
 await page.screenshot({path:path.join(out,'gallery-desktop.png'),fullPage:false});
 await page.setViewportSize({width:390,height:844});check('Mobile gallery avoids body horizontal overflow',await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));await page.screenshot({path:path.join(out,'gallery-mobile.png'),fullPage:false});
 check('No browser JavaScript errors',errors.length===0,errors);
 await fs.writeFile(path.join(out,'GALLERY BROWSER TEST.json'),JSON.stringify({date:'2026-12-17',scope:'Isolated headless Chromium testing of locally authored gallery only, not BI provider acceptance',checks,passed:checks.every(c=>c.passed),nativeProviderTests:0},null,2)+'\n');
 console.log(JSON.stringify({checks:checks.length,passed:true}));
}catch(e){await fs.writeFile(path.join(out,'GALLERY BROWSER TEST.json'),JSON.stringify({date:'2026-12-17',checks,passed:false,error:String(e),scope:'Local gallery testing; no BI provider test'},null,2)+'\n');console.log(String(e));process.exitCode=1;}
finally{if(browser)await browser.close();}

