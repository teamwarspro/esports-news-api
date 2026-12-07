// Node.js 18+ — run on your server, never in browser code.
// TEAMWARS_KEY = your free key from https://teamwars.pro/api/docs/news
const res = await fetch("https://teamwars.pro/api/v1/free/news?lang=en&limit=10", {
  headers: { Authorization: "Bearer " + process.env.TEAMWARS_KEY }
});
if (!res.ok) throw new Error("HTTP " + res.status);
const { data, meta } = await res.json();
for (const story of data) {
  console.log(story.published_at, story.title, story.source_url);
}
// Next page: add &cursor=<meta.next_cursor>
