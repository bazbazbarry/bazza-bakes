// Community numbers. Everyone gets the kitchen count; the original kitchen (Baz's) gets the full picture.
const { redis, kidOk } = require('./_lib');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    const ids = (await redis(['SMEMBERS', 'bb:kitchens'])) || [];
    const k = req.query && req.query.k;
    const admin = kidOk(k) && k === (await redis(['GET', 'bb:legacy']));
    if (!admin) return res.status(200).json({ kitchens: ids.length });
    const now = Date.now(), list = [];
    let bakers = 0, loaves = 0, baking = 0, active = 0;
    for (const id of ids) {
      const [meta, data] = await Promise.all([redis(['HGETALL', 'k:' + id + ':meta']), redis(['GET', 'k:' + id + ':data'])]);
      const m = {}; for (let i = 0; i < (meta || []).length; i += 2) m[meta[i]] = meta[i + 1];
      const d = data ? JSON.parse(data) : {};
      const people = Object.keys(d.people || {}).length;
      const loafs = (d.projects || []).filter((p) => p.type === 'loaf');
      const done = loafs.filter((p) => p.log && p.log.cool).length;
      const live = loafs.filter((p) => !(p.log && p.log.cool) && p.last).length;
      const last = Number(m.last || m.created || 0);
      bakers += people; loaves += done; baking += live; if (now - last < 7 * 864e5) active++;
      list.push({ name: m.name || 'Kitchen', created: Number(m.created || 0), last, bakers: people, loaves: done, baking: live, mine: id === k });
    }
    list.sort((a, b) => b.last - a.last);
    return res.status(200).json({ kitchens: ids.length, bakers, loaves, baking, active, list });
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
