const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: 900, height: 1200 },
    deviceScaleFactor: 2, // 1800x2400 = 600 DPI at 3x4in
  });
  await page.goto('file://' + path.resolve(__dirname, 'ad1_estrella_tile.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);

  await page.screenshot({
    path: path.resolve(__dirname, 'estrella_ad1_tile_1800x2400.png'),
    type: 'png',
  });

  // Vector source file: text stays selectable/vector in the PDF
  await page.pdf({
    path: path.resolve(__dirname, 'estrella_ad1_tile_source.pdf'),
    width: '3in',
    height: '4in',
    printBackground: true,
    pageRanges: '1',
    margin: { top: 0, bottom: 0, left: 0, right: 0 },
  });

  await browser.close();
  console.log('done');
})();
