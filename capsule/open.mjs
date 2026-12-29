// 到期后解密 capsule/letter.enc,写出 capsule/letter.txt
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { pbkdf2Sync, createDecipheriv } from 'node:crypto';

const OPEN_AT = new Date('2027-12-31T00:00:00+08:00');   // 开启时间,可修改
const file = new URL('letter.enc', import.meta.url);

if (!existsSync(file)) { console.log('还没有胶囊'); process.exit(0); }
if (Date.now() < OPEN_AT) { console.log('时间未到'); process.exit(0); }
if (!process.env.CAPSULE_KEY) throw new Error('缺少 CAPSULE_KEY');

const [salt, iv, data] = readFileSync(file, 'utf8').trim().split('.').map(s => Buffer.from(s, 'base64'));
const key = pbkdf2Sync(process.env.CAPSULE_KEY, salt, 600000, 32, 'sha256');
const d = createDecipheriv('aes-256-gcm', key, iv);
d.setAuthTag(data.subarray(-16));
writeFileSync(new URL('letter.txt', import.meta.url), Buffer.concat([d.update(data.subarray(0, -16)), d.final()]));
console.log('胶囊已开启');
