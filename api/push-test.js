// Sends a test alert straight away to one person's phones.
const { pushTo, body, PEOPLE } = require('./_lib');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).end();
  try {
    const b = await body(req);
    if (!PEOPLE.includes(b.person)) return res.status(400).json({ error: 'person' });
    const sent = await pushTo(b.person, { title: 'Bazza Bakes', body: 'Alerts are working. This phone will go off when a step is due.', url: '/', tag: 'test' });
    return res.status(200).json({ sent });
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
