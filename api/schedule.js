// One scheduled alert per bake: replaces any earlier one, or cancels it.
const { redis, secret, body, personOk, kitchen, QSTASH_TOKEN, QSTASH_URL } = require('./_lib');
const clip = (s, n) => String(s || '').slice(0, n);

async function drop(id) {
  if (!id || !QSTASH_TOKEN) return;
  try { await fetch(QSTASH_URL + '/v2/messages/' + encodeURIComponent(id), { method: 'DELETE', headers: { Authorization: 'Bearer ' + QSTASH_TOKEN } }); } catch (e) {}
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).end();
  try {
    if (!QSTASH_TOKEN) return res.status(503).json({ error: 'no-scheduler' });
    const b = await body(req);
    const k = await kitchen(req);
    if (!k) return res.status(404).json({ error: 'no-kitchen' });
    const pid = clip(b.pid, 40).replace(/[^A-Za-z0-9_-]/g, '');
    if (!pid) return res.status(400).json({ error: 'pid' });
    const slot = 'k:' + k + ':q:' + pid;
    const prev = JSON.parse((await redis(['GET', slot])) || 'null');
    if (b.cancel) { await drop(prev && prev.id); await redis(['DEL', slot]); return res.status(200).json({ ok: true, cancelled: true }); }
    if (!personOk(b.person)) return res.status(400).json({ error: 'person' });
    const at = Math.round(Number(b.at) / 1000);
    const now = Math.round(Date.now() / 1000);
    if (!(at > now + 10 && at < now + 7 * 86400)) return res.status(400).json({ error: 'time' });
    const key = clip(b.key, 200);
    if (prev && prev.key === key) return res.status(200).json({ ok: true, same: true });
    await drop(prev && prev.id);
    const dest = 'https://' + req.headers.host + '/api/notify';
    const r = await fetch(QSTASH_URL + '/v2/publish/' + dest, {
      method: 'POST',
      headers: {
        Authorization: 'Bearer ' + QSTASH_TOKEN,
        'Content-Type': 'application/json',
        'Upstash-Not-Before': String(at),
        'Upstash-Retries': '2',
        'Upstash-Forward-X-Bb-Secret': await secret(),
      },
      body: JSON.stringify({ k, pid, person: b.person, title: clip(b.title, 120), body: clip(b.body, 300), url: '/?k=' + k + '#p-' + pid }),
    });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || !j.messageId) return res.status(502).json({ error: 'qstash', detail: j });
    await redis(['SET', slot, JSON.stringify({ id: j.messageId, key }), 'EX', String(8 * 86400)]);
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
