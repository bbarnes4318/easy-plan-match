import crypto from 'node:crypto';
import {handler} from '../server.mjs';
const digest=v=>crypto.createHash('sha256').update(v).digest();
export default async function review(req,res){
  res.setHeader('Cache-Control','private, no-store');res.setHeader('X-Robots-Tag','noindex, nofollow');
  const password=process.env.REVIEW_PASSWORD;
  if(!password||password.length<16){res.statusCode=503;return res.end('Review access is not configured.');}
  const expected='Basic '+Buffer.from('review:'+password).toString('base64');
  if(!crypto.timingSafeEqual(digest(req.headers.authorization||''),digest(expected))){res.statusCode=401;res.setHeader('WWW-Authenticate','Basic realm="EasyPlanMatch review", charset="UTF-8"');return res.end('Authentication required.');}
  const url=new URL(req.url,'https://review.invalid');
  const route=url.searchParams.get('__review_path')||url.pathname;
  return handler(req,res,route);
}
