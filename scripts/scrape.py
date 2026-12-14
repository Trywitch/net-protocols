"""Scrape Protocol Explorer (RU) into structured JSON + readable text.

The site is a client-rendered React SPA. This script drives Chromium with
Playwright, switches the UI to Russian, then for every protocol collects:
  * overview (name, subtitle, description, facts)
  * every lesson step (title, subtitle, detail text, facts)
  * the full packet-flow table (legend + rows)
Raw output is written to _raw/.
"""
import asyncio
import json
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright

URL = "https://protocol-explorer-alpha.vercel.app/"
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "_raw"
OUT = RAW / "protocols"
OUT.mkdir(parents=True, exist_ok=True)
(RAW / "logs").mkdir(parents=True, exist_ok=True)


def log(msg: str) -> None:
    print(msg, flush=True)
    with (RAW / "logs" / "scrape.log").open("a", encoding="utf-8") as fh:
        fh.write(msg + "\n")


async def collect(page, proto: dict) -> dict:
    pid = proto["lesson"]
    item = page.locator(f"li.proto[data-lesson='{pid}']")
    await item.locator(".proto-row").click()
    await page.wait_for_timeout(700)
    if "is-open" not in (await item.get_attribute("class") or ""):
        await item.locator(".proto-row").click()
        await page.wait_for_timeout(500)

    data = dict(proto)
    data["overview"] = await page.evaluate(
        """() => {
          const body = document.querySelector('.overview-body[data-view="overview"]');
          const facts = [...body.querySelectorAll('.overview-facts > div')].map(d => ({
            term: d.querySelector('dt')?.innerText.trim() || '',
            value: d.querySelector('dd')?.innerText.trim() || ''
          }));
          return {
            title: body.querySelector('h3')?.innerText.trim() || '',
            badge: body.querySelector('.badge')?.innerText.trim() || '',
            full: body.querySelector('.overview-full')?.innerText.trim() || '',
            description: body.querySelector('.overview-desc')?.innerText.trim() || '',
            facts
          };
        }"""
    )

    data["packets"] = await page.evaluate(
        """() => {
          const sec = document.querySelector('section.panel.packets');
          const rows = [...sec.querySelectorAll('tbody tr')].map(tr =>
            [...tr.querySelectorAll('td')].map(td => td.innerText.trim()))
            .filter(cells => cells.length >= 7 && /^\\d+$/.test(cells[0] || ''));
          const legend = [
            ...[...sec.querySelectorAll('.packet-legend .legend-item')].map(e => e.innerText.trim()),
            ...[...sec.querySelectorAll('.packet-legend .legend-note')].map(e => e.innerText.trim())
          ].filter(Boolean);
          return {legend, rows, text: sec.innerText.trim()};
        }"""
    )

    n = await item.locator(".step-btn").count()
    steps = []
    for i in range(n):
        btn = item.locator(".step-btn").nth(i)
        try:
            await btn.scroll_into_view_if_needed(timeout=3000)
            await btn.click(timeout=5000)
        except Exception:
            await item.locator(".step-btn").nth(i).click(force=True)
        await page.wait_for_timeout(450)
        step = await page.evaluate(
            """() => {
              const body = document.querySelector('.overview-body.explain');
              const facts = [...body.querySelectorAll('.explain-facts > div')].map(d => ({
                term: d.querySelector('dt')?.innerText.trim() || '',
                value: d.querySelector('dd')?.innerText.trim() || ''
              }));
              return {
                label: body.querySelector('.explain-label')?.innerText.trim() || '',
                title: body.querySelector('.explain-title')?.innerText.trim() || '',
                desc: body.querySelector('.explain-sub')?.innerText.trim() || '',
                detail: body.querySelector('.explain-text')?.innerText.trim() || '',
                facts
              };
            }"""
        )
        steps.append(step)
    data["steps"] = steps

    # Back to overview view for the next protocol.
    try:
        await item.locator(".proto-row").click()
        await page.wait_for_timeout(150)
        await item.locator(".proto-row").click()
    except Exception:
        pass
    return data


def to_text(d: dict) -> str:
    lines = [
        f"# {d['name']} — {d['full']}",
        f"Группа: {d['group']} | lesson id: {d['lesson']}",
        "",
        "## Обзор",
        f"Заголовок: {d['overview']['title']} ({d['overview']['badge']})",
        f"Полное имя: {d['overview']['full']}",
        "",
        d["overview"]["description"],
        "",
        "Факты:",
    ]
    for f in d["overview"]["facts"]:
        lines.append(f"- {f['term']}: {f['value']}")
    lines += ["", f"## Шаги ({len(d['steps'])})"]
    for i, s in enumerate(d["steps"], 1):
        lines += [
            "",
            f"### {i}. {s['title']} — {s['desc']}",
            s["detail"],
        ]
        for f in s["facts"]:
            lines.append(f"- {f['term']}: {f['value']}")
    lines += ["", "## Поток пакетов"]
    if d["packets"]["legend"]:
        lines.append("Легенда: " + " · ".join(d["packets"]["legend"]))
    lines.append("")
    lines.append("№\tВРЕМЯ\tИСТОЧНИК\tНАЗНАЧЕНИЕ\tПРОТОКОЛ\tИНФО\tРАЗМЕР")
    for r in d["packets"]["rows"]:
        lines.append("\t".join(r))
    return "\n".join(lines) + "\n"


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1600, "height": 1000})
        await page.goto(URL, wait_until="domcontentloaded")
        await page.wait_for_timeout(3000)
        await page.get_by_role("button", name="Language").click()
        await page.wait_for_timeout(300)
        await page.locator("button", has_text="Русский").last.click()
        await page.wait_for_timeout(1000)

        meta = await page.evaluate(
            """() => {
              const protos = [...document.querySelectorAll('li.proto')].map(li => ({
                name: li.querySelector('.proto-name')?.innerText.trim() || '',
                full: li.querySelector('.proto-full')?.innerText.trim() || '',
                group: li.dataset.group || '',
                lesson: li.dataset.lesson || ''
              }));
              const groups = [...document.querySelectorAll('.tabs .tab')].map(t => ({
                label: t.innerText.trim().split('\\n')[0],
                count: t.innerText.trim().split('\\n')[1] || '',
                group: t.dataset.group
              }));
              const osi = [...document.querySelectorAll('.osi-chips span')].map(s => ({
                layer: s.dataset.layer, title: s.title
              }));
              const nodes = [...document.querySelectorAll('svg text')].map(t => t.textContent.trim())
                .filter(t => t && !/^\\d+$/.test(t));
              return {protos, groups, osi, nodes, title: document.title, url: location.href};
            }"""
        )
        log(f"protocols: {len(meta['protos'])}")
        (RAW / "index.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        # keyboard shortcuts dialog
        try:
            await page.get_by_role("button", name="Сочетания клавиш").click()
            await page.wait_for_timeout(500)
            shortcuts = await page.locator("dialog.shortcuts").inner_text()
            (RAW / "shortcuts.txt").write_text(shortcuts, encoding="utf-8")
            await page.keyboard.press("Escape")
            await page.wait_for_timeout(300)
        except Exception as e:
            log(f"shortcuts failed: {e}")

        limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(meta["protos"])
        all_data = []
        errors = []
        for idx, proto in enumerate(meta["protos"][:limit], 1):
            pid = proto["lesson"]
            if not pid:
                errors.append({"name": proto["name"], "error": "no lesson id"})
                continue
            try:
                d = await collect(page, proto)
                (OUT / f"{pid}.json").write_text(
                    json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8"
                )
                (OUT / f"{pid}.txt").write_text(to_text(d), encoding="utf-8")
                all_data.append(d)
                log(f"[{idx:02d}/{len(meta['protos'])}] OK {proto['name']} — steps: {len(d['steps'])}, packets: {len(d['packets']['rows'])}")
            except Exception as e:
                log(f"[{idx:02d}/{len(meta['protos'])}] FAIL {proto['name']}: {e}")
                errors.append({"name": proto["name"], "lesson": pid, "error": str(e)})
                # recover: reload page, switch to RU again
                try:
                    await page.goto(URL, wait_until="domcontentloaded")
                    await page.wait_for_timeout(2500)
                    await page.get_by_role("button", name="Language").click()
                    await page.wait_for_timeout(300)
                    await page.locator("button", has_text="Русский").last.click()
                    await page.wait_for_timeout(900)
                    await page.locator(f"li.proto[data-lesson='{pid}'] .proto-row").click()
                    await page.wait_for_timeout(500)
                except Exception:
                    pass

        (RAW / "protocols.json").write_text(
            json.dumps(all_data, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (RAW / "errors.json").write_text(
            json.dumps(errors, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        log(f"DONE: {len(all_data)} ok, {len(errors)} failed")
        await browser.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    asyncio.run(main())
