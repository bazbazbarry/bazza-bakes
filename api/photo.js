// Loaf photos: top-down, optional side-on (the ear) and crumb shots per loaf, already cropped to 1080x1920 JPEG by the app.
// POST ?k=&pid=&kind= {data:'data:image/jpeg;base64,...'}  GET ?k=&pid=&kind=  DELETE ?k=&pid=&kind=
const { redis, body, kitchen } = require('./_lib');
const KINDS = ['top', 'side', 'crumb'];

module.exports = async (req, res) => {
  try {
    const k = await kitchen(req);
    if (!k) return res.status(404).json({ error: 'no-kitchen' });
    const q = req.query || {};
    const pid = String(q.pid || '').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 40);
    const kind = KINDS.includes(q.kind) ? q.kind : null;
    if (!pid || !kind) return res.status(400).json({ error: 'pid-kind' });
    const key = 'k:' + k + ':img:' + pid + ':' + kind;
    if (req.method === 'GET') {
      const d = await redis(['GET', key]);
      if (!d) return res.status(404).end();
      const m = /^data:image\/jpeg;base64,(.+)$/.exec(d);
      if (!m) return res.status(500).end();
      res.setHeader('Content-Type', 'image/jpeg');
      res.setHeader('Cache-Control', 'private, max-age=31536000, immutable');
      return res.status(200).send(Buffer.from(m[1], 'base64'));
    }
    if (req.method === 'POST') {
      const b = await body(req);
      if (typeof b.data !== 'string' || !/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(b.data)) return res.status(400).json({ error: 'jpeg' });
      if (b.data.length > 900000) return res.status(413).json({ error: 'too-big' });
      await redis(['SET', key, b.data]);
      return res.status(200).json({ ok: true });
    }
    if (req.method === 'DELETE') { await redis(['DEL', key]); return res.status(200).json({ ok: true }); }
    return res.status(405).end();
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
