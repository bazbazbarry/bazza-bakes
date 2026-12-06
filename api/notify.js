// Called by the scheduler at the right time; sends the alert to the person's phones.
const { redis, secret, pushTo, body, personOk, kidOk } = require('./_lib');
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).end();
  try {
    if (req.headers['x-bb-secret'] !== (await secret())) return res.status(401).end();
    const b = await body(req);
    if (!personOk(b.person)) return res.status(400).end();
    const k = kidOk(b.k) ? b.k : await redis(['GET', 'bb:legacy']); // alerts booked before kitchens existed
    if (!k) return res.status(200).json({ sent: 0 });
    const sent = await pushTo(k, b.person, { title: b.title, body: b.body, url: b.url, tag: b.pid });
    await redis(['DEL', 'k:' + k + ':q:' + b.pid]);
    return res.status(200).json({ sent });
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
