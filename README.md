# Free Esports News API — Valorant, CS2 & more: tournament news in 28 languages

Free, read-only esports news API from [TEAMWARS](https://teamwars.pro/en), the esports tournament platform.
Esports tournament recap stories for **Valorant**, **CS2** and more games, as **JSON** or **RSS**, in **28 languages**. Filter by game with `game=valorant` or `game=cs2`.

- Docs: https://teamwars.pro/api/docs/news
- RSS (no key): `https://teamwars.pro/api/v1/free/rss?lang=en`
- JSON (free key): `https://teamwars.pro/api/v1/free/news?lang=en`

## Get a free key
Create a TEAMWARS account, open the API page and copy your key. Send it in the `Authorization` header from your server — never from browser code.

## Quick start

RSS, no key:
```bash
curl "https://teamwars.pro/api/v1/free/rss?lang=en"
```

JSON:
```bash
curl -H "Authorization: Bearer tw_live_YOUR_KEY" \
  "https://teamwars.pro/api/v1/free/news?lang=en&limit=10"
```

More: [Node.js](examples/node.js) · [Python](examples/python.py)

## What a story contains
`id`, `title`, `published_at`, `image_url`, `source_url`, plus links to the `tournament`, its `teams` and `players`. Older stories: pass `meta.next_cursor` as `?cursor=`.

## Parameters
| Name | Example | Meaning |
|---|---|---|
| `game` | `valorant`, `cs2` | Filter by game |
| `lang` | `en`, `de`, `tr`, `es`, `pt`, `ar` … | Story language (28 supported) |
| `since` | `2026-11-01T00:00:00Z` | Only stories after this time (ISO 8601) |
| `month` | `2026-10` | Monthly archive |
| `cursor` | from `meta.next_cursor` | Next page |
| `limit` | `10` | Up to 10 |

## Limits
Free key: 10 news items per day, up to 30 requests per minute. Each story links back to its source page on teamwars.pro.

## Use cases
Discord bots, team and community websites, esports newsletters, news readers.

## Links
- Esports tournaments: https://teamwars.pro/en/tournaments
- Esports news: https://teamwars.pro/en/news
- MCP server for AI assistants: https://teamwars.pro/mcp

## License
The example code in this repository is MIT licensed. News content and the API itself are provided by TEAMWARS under the terms on https://teamwars.pro/api/docs/news.
