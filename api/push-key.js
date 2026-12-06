const { vapid } = require('./_lib');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try { res.status(200).json({ key: (await vapid()).publicKey }); }
  catch (e) { res.status(503).json({ error: String(e.message || e) }); }
};
