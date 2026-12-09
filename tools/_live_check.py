import asyncio, json
from playwright.async_api import async_playwright

URL = "https://spaltino.github.io/sushimarajaro-map/"

async def m():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        out = {}
        for w, h, mob in ((1440, 900, False), (390, 844, True)):
            ctx = await b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, has_touch=mob)
            pg = await ctx.new_page()
            errs, bad = [], []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m2: errs.append(m2.text) if m2.type == "error" else None)
            pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            await pg.goto(URL, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(1500)
            cards = await pg.eval_on_selector_all(".card", "e=>e.length")
            await pg.click("[data-gate='jp']")
            await pg.wait_for_timeout(1200)
            tiles = await pg.eval_on_selector_all(".leaflet-tile", "e=>e.length")
            silk = await pg.evaluate("""() => {
              const c=[...document.querySelectorAll('.card')].find(x=>x.innerText.includes('도쿄 실크'));
              return c ? c.innerText.split('\\n').slice(0,6) : null;
            }""")
            out[str(w)] = {"cards": cards, "tiles": tiles, "silk": silk, "errs": errs[:5], "bad": bad[:5],
                           "hscroll": await pg.evaluate("document.documentElement.scrollWidth>document.documentElement.clientWidth")}
            await ctx.close()
        print(json.dumps(out, ensure_ascii=False, indent=1))
        await b.close()

asyncio.run(m())
