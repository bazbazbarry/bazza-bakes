// Shared state for Bazza Bakes: one JSON document in Upstash Redis with a version number.
// GET returns {ver, data}. PUT {ver, data} saves only if ver still matches, else 409 with the latest.
// Find the Upstash REST credentials whatever prefix the Vercel integration gave them.
const envKey = (re) => Object.keys(process.env).find((k) => re.test(k) && !/READ_ONLY/.test(k));
const URL_ = process.env[envKey(/(KV_REST_API|REDIS_REST)_URL$/)];
const TOKEN = process.env[envKey(/(KV_REST_API|REDIS_REST)_TOKEN$/)];
const LUA = "local v=tonumber(redis.call('GET',KEYS[2]) or '0') if v~=tonumber(ARGV[1]) then return -1 end redis.call('SET',KEYS[1],ARGV[2]) return redis.call('INCR',KEYS[2])";

async function redis(cmd) {
  const r = await fetch(URL_, {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify(cmd),
  });
  const j = await r.json();
  if (j.error) throw new Error(j.error);
  return j.result;
}

async function current() {
  const [d, v] = await Promise.all([redis(['GET', 'bb:data']), redis(['GET', 'bb:ver'])]);
  return { ver: Number(v || 0), data: d ? JSON.parse(d) : null };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (!URL_ || !TOKEN) return res.status(503).json({ error: 'no-db' });
  try {
    if (req.method === 'GET') return res.status(200).json(await current());
    if (req.method === 'PUT') {
      let b = req.body;
      if (typeof b === 'string') b = JSON.parse(b);
      if (!b || typeof b.data !== 'object' || typeof b.ver !== 'number') return res.status(400).json({ error: 'bad-body' });
      const s = JSON.stringify(b.data);
      if (s.length > 200000) return res.status(413).json({ error: 'too-big' });
      const nv = await redis(['EVAL', LUA, '2', 'bb:data', 'bb:ver', String(b.ver), s]);
      if (nv === -1) return res.status(409).json(await current());
      return res.status(200).json({ ver: nv });
    }
    res.setHeader('Allow', 'GET, PUT');
    return res.status(405).end();
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
