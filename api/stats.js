// Community numbers.
// Everyone gets the kitchen count and this year's "Baked" totals (loaves, kitchens that baked, busiest kitchen).
// The original kitchen (Baz's) also gets the full list of kitchens for the community panel.
const { redis, kidOk } = require('./_lib');

const baked = (p) => p.type === 'loaf' && p.log && p.log.cool && !(p.outcome && p.outcome.r === 'abandoned');

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    const ids = (await redis(['SMEMBERS', 'bb:kitchens'])) || [];
    const k = req.query && req.query.k;
    const y = Number((req.query && req.query.y) || new Date().getFullYear());
    const admin = kidOk(k) && k === (await redis(['GET', 'bb:legacy']));
    const now = Date.now(), list = [];
    let bakers = 0, loaves = 0, baking = 0, active = 0, yearLoaves = 0, yearKitchens = 0, busiest = null;
    for (const id of ids) {
      const [meta, data] = await Promise.all([redis(['HGETALL', 'k:' + id + ':meta']), redis(['GET', 'k:' + id + ':data'])]);
      const m = {}; for (let i = 0; i < (meta || []).length; i += 2) m[meta[i]] = meta[i + 1];
      const d = data ? JSON.parse(data) : {};
      const people = Object.keys(d.people || {}).length;
      const loafs = (d.projects || []).filter((p) => p.type === 'loaf');
      const done = loafs.filter(baked).reduce((a, p) => a + (p.loaves || 1), 0);
      const live = loafs.filter((p) => !(p.log && p.log.cool) && p.last && !p.outcome).length;
      const inYear = loafs.filter((p) => baked(p) && new Date(p.log.cool).getFullYear() === y).reduce((a, p) => a + (p.loaves || 1), 0);
      const last = Number(m.last || m.created || 0);
      const name = (d.kitchen && d.kitchen.name) || m.name || 'A kitchen';
      bakers += people; loaves += done; baking += live; if (now - last < 7 * 864e5) active++;
      if (inYear) { yearLoaves += inYear; yearKitchens++; if (!busiest || inYear > busiest.loaves) busiest = { name, loaves: inYear, mine: id === k }; }
      list.push({ name, created: Number(m.created || 0), last, bakers: people, loaves: done, baking: live, mine: id === k });
    }
    const out = { kitchens: ids.length, year: { y, loaves: yearLoaves, kitchens: yearKitchens, busiest } };
    if (!admin) return res.status(200).json(out);
    list.sort((a, b) => b.last - a.last);
    return res.status(200).json(Object.assign(out, { bakers, loaves, baking, active, list }));
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
