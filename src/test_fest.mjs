// node src/test_fest.mjs
import assert from 'node:assert/strict';
import {pick,LOOKS} from '../fest.js';
const days={'2026-11-28':undefined,'2026-11-29':'advent','2026-12-23':'advent','2026-12-24':'christmas','2026-12-26':'christmas','2026-12-27':undefined,'2026-12-31':'newyear','2027-01-02':'newyear','2027-01-03':undefined,
  '2027-02-04':undefined,'2026-02-16':'spring','2026-09-25':'moon','2027-02-05':'spring','2027-02-06':'spring','2027-02-12':'spring','2027-02-13':undefined,'2027-02-20':'lantern','2027-02-21':undefined,'2027-03-08':'women','2027-03-27':undefined,'2027-03-28':'easter','2027-03-29':'easter','2027-03-30':undefined,
  '2027-05-01':'labour','2027-06-09':'dragon','2027-08-08':'qixi','2027-09-15':'moon','2027-10-01':'china','2027-10-03':'unity','2027-10-04':undefined,'2028-01-25':'spring','2028-01-26':'spring','2041-01-01':'newyear','2041-06-03':undefined,'2028-04-16':'easter','2029-04-01':'easter','2028-10-03':'moon'};
for(const[d,want]of Object.entries(days))for(const h of['00:01','23:59'])assert.equal(pick(new Date(`${d}T${h}`)),want,`${d} ${h}`);
for(const[k,l]of Object.entries(LOOKS))assert.ok(l.say.en&&l.say.de&&l.say.zh&&l.c.length===3,k);
console.log('ok');
