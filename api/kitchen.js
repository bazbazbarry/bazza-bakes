// Kitchens: create one, check one exists, or move the original single-kitchen data into its own kitchen.
const crypto = require('crypto');
const { redis, body, kidOk } = require('./_lib');
const newId = () => { const a = 'abcdefghjkmnpqrstuvwxyz23456789'; let s = ''; const b = crypto.randomBytes(10); for (const x of b) s += a[x % a.length]; return s; };

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    if (req.method === 'GET') {
      const k = req.query && req.query.k;
      if (!kidOk(k)) return res.status(200).json({ exists: false });
      const ok = await redis(['SISMEMBER', 'bb:kitchens', k]);
      const name = ok ? await redis(['HGET', 'k:' + k + ':meta', 'name']) : null;
      return res.status(200).json({ exists: !!ok, name: name || '' });
    }
    if (req.method !== 'POST') return res.status(405).end();
    const b = await body(req);
    if (b.action === 'create') {
      const name = String(b.name || '').trim().slice(0, 60) || 'My kitchen';
      let k = newId();
      while (await redis(['SISMEMBER', 'bb:kitchens', k])) k = newId();
      await redis(['SADD', 'bb:kitchens', k]);
      await redis(['HSET', 'k:' + k + ':meta', 'name', name, 'created', String(Date.now()), 'last', String(Date.now())]);
      return res.status(200).json({ k });
    }
    if (b.action === 'legacy') {
      // The first version kept one shared document; move it (and saved phones) into a kitchen of its own, once.
      const existing = await redis(['GET', 'bb:legacy']);
      if (existing) return res.status(200).json({ k: existing });
      const data = await redis(['GET', 'bb:data']);
      if (!data) return res.status(404).json({ error: 'no-legacy' });
      const k = newId();
      if (!(await redis(['SET', 'bb:legacy', k, 'NX']))) return res.status(200).json({ k: await redis(['GET', 'bb:legacy']) });
      const d = JSON.parse(data);
      d.kitchen = d.kitchen || { name: "Baz and Bels' kitchen" };
      d.people = { baz: Object.assign({ name: 'Baz' }, d.people && d.people.baz), bel: Object.assign({ name: 'Bels' }, d.people && d.people.bel) };
      d.v = 3;
      await redis(['SET', 'k:' + k + ':data', JSON.stringify(d)]);
      await redis(['SET', 'k:' + k + ':ver', '1']);
      for (const p of ['baz', 'bel']) {
        const subs = (await redis(['HGETALL', 'bb:subs:' + p])) || [];
        for (let i = 0; i < subs.length; i += 2) await redis(['HSET', 'k:' + k + ':subs:' + p, subs[i], subs[i + 1]]);
      }
      await redis(['SADD', 'bb:kitchens', k]);
      await redis(['HSET', 'k:' + k + ':meta', 'name', d.kitchen.name, 'created', String(Date.now()), 'last', String(Date.now())]);
      return res.status(200).json({ k });
    }
    if (b.action === 'delete') {
      // Delete a kitchen and everything in it: bakes, photos, alert subscriptions, scheduled alerts.
      const k = b.k;
      if (!kidOk(k) || !(await redis(['SISMEMBER', 'bb:kitchens', k]))) return res.status(404).json({ error: 'not-found' });
      if (k === (await redis(['GET', 'bb:legacy']))) return res.status(403).json({ error: 'protected' });
      await redis(['SREM', 'bb:kitchens', k]);
      let cur = '0';
      do {
        const [next, keys] = await redis(['SCAN', cur, 'MATCH', 'k:' + k + ':*', 'COUNT', '500']);
        if (keys.length) await redis(['DEL', ...keys]);
        cur = next;
      } while (cur !== '0');
      return res.status(200).json({ ok: true });
    }
    return res.status(400).json({ error: 'action' });
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
