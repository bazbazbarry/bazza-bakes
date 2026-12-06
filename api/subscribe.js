// Save (POST) or forget (DELETE) one phone's push subscription for a person.
const { redis, body, personOk, kitchen } = require('./_lib');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    const b = await body(req);
    const k = await kitchen(req);
    if (!k) return res.status(404).json({ error: 'no-kitchen' });
    if (!personOk(b.person)) return res.status(400).json({ error: 'person' });
    const key = (p) => 'k:' + k + ':subs:' + p;
    if (req.method === 'POST') {
      const s = b.sub;
      if (!s || typeof s.endpoint !== 'string' || !/^https:\/\//.test(s.endpoint) || !s.keys) return res.status(400).json({ error: 'sub' });
      for (const p of (b.others || [])) if (personOk(p) && p !== b.person) await redis(['HDEL', key(p), s.endpoint]);
      await redis(['HSET', key(b.person), s.endpoint, JSON.stringify({ endpoint: s.endpoint, keys: s.keys })]);
      return res.status(200).json({ ok: true });
    }
    if (req.method === 'DELETE') {
      if (typeof b.endpoint === 'string') await redis(['HDEL', key(b.person), b.endpoint]);
      return res.status(200).json({ ok: true });
    }
    return res.status(405).end();
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
