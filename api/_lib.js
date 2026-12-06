// Shared helpers for the Bazza Bakes API (files starting with _ are not routes on Vercel).
const crypto = require('crypto');
const webpush = require('web-push');

// Find an env var whatever prefix a Vercel integration gave it.
const env = (re, skip) => {
  const k = Object.keys(process.env).find((key) => re.test(key) && !(skip && skip.test(key)));
  return k ? process.env[k] : undefined;
};
const REDIS_URL = env(/(KV_REST_API|REDIS_REST)_URL$/, /READ_ONLY/);
const REDIS_TOKEN = env(/(KV_REST_API|REDIS_REST)_TOKEN$/, /READ_ONLY/);
const QSTASH_TOKEN = env(/QSTASH_TOKEN$/);
const QSTASH_URL = (env(/QSTASH_URL$/) || 'https://qstash.upstash.io').replace(/\/$/, '');

async function redis(cmd) {
  if (!REDIS_URL || !REDIS_TOKEN) throw new Error('no-db');
  const r = await fetch(REDIS_URL, {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + REDIS_TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify(cmd),
  });
  const j = await r.json();
  if (j.error) throw new Error(j.error);
  return j.result;
}

// VAPID keys: from env if set, otherwise generated once and kept in Redis.
let keys = null;
async function vapid() {
  if (keys) return keys;
  if (process.env.VAPID_PUBLIC_KEY && process.env.VAPID_PRIVATE_KEY) {
    keys = { publicKey: process.env.VAPID_PUBLIC_KEY, privateKey: process.env.VAPID_PRIVATE_KEY };
  } else {
    let saved = await redis(['GET', 'bb:vapid']);
    if (!saved) {
      await redis(['SET', 'bb:vapid', JSON.stringify(webpush.generateVAPIDKeys()), 'NX']);
      saved = await redis(['GET', 'bb:vapid']);
    }
    keys = JSON.parse(saved);
  }
  webpush.setVapidDetails('https://bazza-bakes.vercel.app', keys.publicKey, keys.privateKey);
  return keys;
}
async function secret() {
  const k = await vapid();
  return crypto.createHash('sha256').update(k.privateKey + ':notify').digest('hex');
}

// Send to every saved phone of one person; forget phones that have gone.
async function pushTo(kid, person, payload) {
  await vapid();
  const key = 'k:' + kid + ':subs:' + person;
  const subs = (await redis(['HGETALL', key])) || [];
  let sent = 0;
  for (let i = 0; i < subs.length; i += 2) {
    try {
      await webpush.sendNotification(JSON.parse(subs[i + 1]), JSON.stringify(payload), { TTL: 3600, urgency: 'high' });
      sent++;
    } catch (e) {
      if (e.statusCode === 404 || e.statusCode === 410) await redis(['HDEL', key, subs[i]]);
    }
  }
  return sent;
}

async function body(req) {
  let b = req.body;
  if (typeof b === 'string') b = JSON.parse(b || '{}');
  return b || {};
}
const personOk = (p) => typeof p === 'string' && /^[a-z0-9_-]{1,24}$/.test(p);
const kidOk = (k) => typeof k === 'string' && /^[a-z0-9]{8,16}$/.test(k);
// a kitchen must exist before anything is stored against it
async function kitchen(req) {
  const k = (req.query && req.query.k) || (req.body && typeof req.body === 'object' && req.body.k);
  if (!kidOk(k)) return null;
  return (await redis(['SISMEMBER', 'bb:kitchens', k])) ? k : null;
}

module.exports = { redis, vapid, secret, pushTo, body, personOk, kidOk, kitchen, QSTASH_TOKEN, QSTASH_URL };
