# SheetLift by DavyLabs

Turn a screenshot of a table into an editable Excel workbook. The image stays on your computer, and the whole tool works offline.

**[Download SheetLift for desktop (.zip)](https://github.com/Dvy-01/SheetLift/releases/latest/download/SheetLift-Download.zip)**

Unzip the download, open **SheetLift.html** in a recent version of desktop Chrome and click **Try sample**. No account or installation needed.

## Try it in 30 seconds

1. Click **Add total** to multiply the last two columns.
2. In the first Hoodie row, change Units from **12** to **20**. The total changes from **540** to **900**.
3. Click **Export .xlsx**. The workbook keeps those totals as Excel formulas.

![The editable sample after changing the first quantity to 20. The first total now reads 900.](docs/preview.png)

## Use your own screenshot

Drop a PNG, JPEG or WebP onto the page. Crop to one straight table with English text, a header row and continuous dark grid lines on a light background. Include all four outside borders. [See the sample image](assets/Orders.png).

Use **Compare with original** to check the results. Click any cell to edit it. Orange highlights flag possible mistakes, but even unmarked numbers can be wrong. Export before closing the tab or loading another image.

- For totals, use plain numbers in the last two columns and a period for decimals.
- Handwriting, merged cells, tilted photos and tables without grid lines can give poor results.
- The first read can take a moment because the browser runs the recognition engine locally.

## Build from source

Developers need Node.js with npm and Python 3.9 or newer. From the repository root, run

```sh
npm ci --ignore-scripts
npm run build
```

The build writes `dist/SheetLift.html` and `dist/SheetLift-Download.zip`. The ZIP also includes the example and a short guide. To check the build, disconnect from the network, open the HTML file and run the sample steps above.

The app uses [Tesseract.js](https://github.com/naptha/tesseract.js) with an embedded English model, [ExcelJS](https://github.com/exceljs/exceljs) and [Inter](https://rsms.me/inter/). Open **Credits and licenses** in the app for third-party notices.
