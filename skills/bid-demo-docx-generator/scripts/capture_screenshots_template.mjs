import { chromium } from 'playwright';
import { mkdir } from 'node:fs/promises';
import path from 'node:path';

const baseUrl = process.argv[2];

if (!baseUrl) {
  throw new Error('缺少截图目标地址。用法：node capture_screenshots_template.mjs http://127.0.0.1:4173');
}

const pages = [
  ['dashboard', '01-dashboard.png']
];

const outputDir = path.resolve('outputs', 'screenshots');
await mkdir(outputDir, { recursive: true });

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({
  viewport: { width: 1440, height: 1100 },
  deviceScaleFactor: 1
});
const page = await context.newPage();

for (const [pageId, filename] of pages) {
  await page.goto(`${baseUrl}/?page=${pageId}`, { waitUntil: 'networkidle' });
  await page.getByTestId(`page-${pageId}`).waitFor({ state: 'visible', timeout: 10000 });
  await page.screenshot({
    path: path.join(outputDir, filename),
    fullPage: true
  });
}

await browser.close();

console.log(`已生成 ${pages.length} 张截图：${outputDir}`);
