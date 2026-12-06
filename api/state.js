// A kitchen's shared state: one JSON document per kitchen with a version number.
// GET ?k= returns {ver, data}. PUT ?k= {ver, data} saves only if ver still matches, else 409 with the latest.
const { redis, kitchen } = require('./_lib');
const LUA = "local v=tonumber(redis.call('GET',KEYS[2]) or '0') if v~=tonumber(ARGV[1]) then return -1 end redis.call('SET',KEYS[1],ARGV[2]) return redis.call('INCR',KEYS[2])";

async function current(k) {
  const [d, v] = await Promise.all([redis(['GET', 'k:' + k + ':data']), redis(['GET', 'k:' + k + ':ver'])]);
  return { ver: Number(v || 0), data: d ? JSON.parse(d) : null };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    const k = await kitchen(req);
    if (!k) return res.status(404).json({ error: 'no-kitchen' });
    if (req.method === 'GET') return res.status(200).json(await current(k));
    if (req.method === 'PUT') {
      let b = req.body;
      if (typeof b === 'string') b = JSON.parse(b);
      if (!b || typeof b.data !== 'object' || typeof b.ver !== 'number') return res.status(400).json({ error: 'bad-body' });
      const s = JSON.stringify(b.data);
      if (s.length > 200000) return res.status(413).json({ error: 'too-big' });
      const nv = await redis(['EVAL', LUA, '2', 'k:' + k + ':data', 'k:' + k + ':ver', String(b.ver), s]);
      if (nv === -1) return res.status(409).json(await current(k));
      const name = b.data && b.data.kitchen && typeof b.data.kitchen.name === 'string' ? b.data.kitchen.name.slice(0, 60) : '';
      await redis(['HSET', 'k:' + k + ':meta', 'last', String(Date.now()), 'name', name]);
      return res.status(200).json({ ver: nv });
    }
    res.setHeader('Allow', 'GET, PUT');
    return res.status(405).end();
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
