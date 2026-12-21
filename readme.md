# متى أزرع؟ | Crop Seasons

**Code Olympics Winter 2026: Sprint discipline**

I wanted a simple answer to a question a farmer in Sudan might ask: when is this crop planted in my area? Crop Seasons looks up planting seasons in a local CSV. You can search by crop, by region, or by both. If you enter just the crop, you can see the regions and seasons listed for it.

## Run it

Use Python 3. No `pip` packages are needed. Open a terminal at the repository root. The browser version needs `web.py` and `index.html` there; the terminal version uses `season.py`. Both use `data/field_crops.csv`.

**Browser version**

```sh
python3 web.py
```

Keep the server running and open <http://127.0.0.1:8000> on the same device. Enter a crop or region in the Arabic form and click **ابحث**. Press `Ctrl+C` in the terminal when you're done. In Termux, `python web.py` also works if Python is installed.

**Terminal version**

```sh
python3 season.py
```

Choose `1` for region, `2` for crop, or `3` for both. In Termux you can also use `python season.py`.

## Try it in the browser

- Search for `ذره` with the region left blank. The search treats it as `ذرة` and shows matching entries, including `ابو سبعين`.
- Search for `القمخ` to see a suggestion for `القمح`. A suggestion is not a search result.
- Add a region to narrow the results. If the crop is known but the region does not match, the page says there is no documented data for that search rather than suggesting a different crop.

## Why I built it this way

- **A CSV is enough for this version.** Both interfaces use `data/field_crops.csv`. I can update the data without changing the search code or setting up a database.
- **Two fields, either one optional.** The browser form sends `crop` and `region` to `/search`. Python compares the entered text against the crop and region in each row and puts matching crops, regions and seasons under the form. Leaving both fields empty shows a prompt.
- **Simple spelling help.** The browser normalizes the known variant `ذره` before filtering. If the crop itself isn't found, Python's `difflib` can offer up to three similar names from the CSV. The user decides which name to search next.
- **Local and small.** The Arabic right-to-left form is plain HTML, and Python serves it with `http.server`. The lookup does not need an internet connection, API key or AI model.

## Data and limits

The lookup can only show what's in the CSV. The dataset is a starting point, not a complete or independently verified calendar for Sudan. No match means the file has no matching record; it doesn't mean the crop can't grow there. This version does not predict planting dates from weather or soil, and it does not estimate yield or prices.

## AI use

I wrote the first terminal version and the original HTML form. I used Instinct to plan the steps, help organize the crop reference material into a CSV, and help with debugging and testing. It generated and tested the spelling alias and suggestion code and the local Python web server. It also made two edits to my HTML form: pointing it to `/search` and adding the marker where Python inserts the results. Instinct helped draft this README and organize my learning notes. The program itself does not use AI when it runs.
