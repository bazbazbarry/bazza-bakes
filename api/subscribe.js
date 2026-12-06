// Save (POST) or forget (DELETE) one phone's push subscription for a person.
const { redis, body, PEOPLE } = require('./_lib');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    const b = await body(req);
    if (!PEOPLE.includes(b.person)) return res.status(400).json({ error: 'person' });
    if (req.method === 'POST') {
      const s = b.sub;
      if (!s || typeof s.endpoint !== 'string' || !/^https:\/\//.test(s.endpoint) || !s.keys) return res.status(400).json({ error: 'sub' });
      for (const p of PEOPLE) if (p !== b.person) await redis(['HDEL', 'bb:subs:' + p, s.endpoint]);
      await redis(['HSET', 'bb:subs:' + b.person, s.endpoint, JSON.stringify({ endpoint: s.endpoint, keys: s.keys })]);
      return res.status(200).json({ ok: true });
    }
    if (req.method === 'DELETE') {
      if (typeof b.endpoint === 'string') await redis(['HDEL', 'bb:subs:' + b.person, b.endpoint]);
      return res.status(200).json({ ok: true });
    }
    return res.status(405).end();
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
