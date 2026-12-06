// Called by the scheduler at the right time; sends the alert to the person's phones.
const { redis, secret, pushTo, body, PEOPLE } = require('./_lib');
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).end();
  try {
    if (req.headers['x-bb-secret'] !== (await secret())) return res.status(401).end();
    const b = await body(req);
    if (!PEOPLE.includes(b.person)) return res.status(400).end();
    const sent = await pushTo(b.person, { title: b.title, body: b.body, url: b.url, tag: b.pid });
    await redis(['DEL', 'bb:q:' + b.pid]);
    return res.status(200).json({ sent });
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
