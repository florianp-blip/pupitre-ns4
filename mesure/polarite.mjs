/* Cherche dans l'en-tête des pianos le bit qui inverse la polarité d'une racine.
   node polarite.mjs DOSSIER_NORRSKEN backup.ns4b */
import fs from 'node:fs';import path from 'node:path';
globalThis.sampleRate=44100;globalThis.AudioWorkletProcessor=class{};globalThis.registerProcessor=()=>{};
const [V,bk]=process.argv.slice(2);for(const f of['npno.js','pianos.js','nsmp.js','reglages.js'])(0,eval)(fs.readFileSync(path.join(V,f),'utf8'));
const VU={'Clavinet D6':'30- 35- 45- 50- 55- 60- 70- 75- 80- 85- 90-','Wurlitzer 1':'31- 35- 44- 49- 59- 69- 75- 79- 84- 94-','Wurlitzer 2':'33- 35- 42- 48- 54- 60- 67- 72- 79- 84- 90-','EP1':'30+ 35- 45+ 50- 55+ 60- 67+ 72+ 80+ 85+ 90-','EP2':'30- 35- 45+ 50- 55- 60- 70+ 75+ 80+ 85- 90-','EP3':'30- 35- 45+ 50+ 55- 60- 70+ 72+ 80+ 85+ 90-','EP4':'30- 35- 45+ 50+ 55- 60- 70+ 75+ 80+ 85- 90-','EP5':'30+ 37+ 42+ 47+ 55+ 61- 67- 72- 79- 84- 91-','EP6':'31+ 37- 44- 48+ 56- 60+ 67+ 73- 79+ 83- 92-'};
const R=globalThis.Reg,f=await fs.openAsBlob(bk);f.name=path.basename(bk);const tout=await R.zip(f),P=[];
for(const[k,l]of Object.entries(VU)){const e=tout.find(e=>/\.npno$/i.test(e.name)&&!/__MACOSX|\/\._/.test(e.name)&&e.name.split('/').pop().replace(/_/g,' ').startsWith(k+' '));if(!e){console.log('absent',k);continue}
  const lib=NordPiano.lire(await R.corps(f,e));P.push({k,lib,b:lib.tete,s:l.split(' ').map(x=>[parseInt(x),x.endsWith('+')?1:0])})}
console.log(P.length,'pianos');const N=P.reduce((a,p)=>a+p.s.length,0);
// 1) tables d'un octet par touche dans l'en-tête
const res=[];const lim=Math.min(...P.map(p=>p.b.length))-128;
for(let o=0;o<Math.min(lim,4096);o++)for(let c=0;c<8;c++){let ok=0;for(const p of P)for(const[r,s]of p.s)if((p.b[o+r]>>c&1)===s)ok++;res.push([Math.max(ok,N-ok),'table 0x'+o.toString(16)+' bit '+c+(ok<N-ok?' inversé':'')])}
// 2) fiches des frappes : chaque octet, chaque bit, pour les banques 0 et 2
const DIR=0x732,REC=118;for(const p of P)p.taille=REC;
for(const taille of[REC])for(let o=0;o<taille;o++)for(let c=0;c<8;c++){let ok=0,t=0;for(const p of P){const d=DIR;for(const[r,s]of p.s)p.lib.strokes.forEach((q,i)=>{if(q.root!==r||q.bank!==0)return;t++;if((p.b[d+i*taille+o]>>c&1)===s)ok++})}res.push([Math.max(ok,t-ok)/t*N,'fiche +0x'+o.toString(16)+' bit '+c+(ok<t-ok?' inversé':'')])}
res.sort((a,b)=>b[0]-a[0]);for(const[x,t]of res.slice(0,15))console.log((x/N*100).toFixed(1)+' %',t);
// 3) mots d'en-tête des blocs audio : bits 8 à 15 du premier mot, et fin du bloc
const m=new Map,note=(k,ok)=>{const q=m.get(k)||[0,0];q[0]+=ok;q[1]++;m.set(k,q)};
for(const p of P)for(const[r,s]of p.s)for(const q of p.lib.strokes)if(q.root===r&&q.bank===0){const B=1022*p.lib.channels,at=q.audioAt,b=p.lib.body;for(let k=0;k<2&&k<q.blocks;k++){const o=at+k*B,w=b[o]<<8|b[o+1],e=b[o+B-2]<<8|b[o+B-1];for(let c=0;c<16;c++){note('bloc '+k+' premier mot bit '+c,(w>>c&1)===s);note('bloc '+k+' dernier mot bit '+c,(e>>c&1)===s)}}}
[...m].map(([k,[a,n]])=>[Math.max(a,n-a)/n*100,k,n]).sort((a,b)=>b[0]-a[0]).slice(0,10).forEach(x=>console.log(x[0].toFixed(1)+' %',x[1],'('+x[2]+')'));
for(const p of P.slice(3,5))console.log(p.k,p.s.map(([r,s])=>{const q=p.lib.strokes.find(q=>q.root===r&&q.bank===0);return r+(s?'+':'-')+' '+[...p.lib.body.subarray(q.audioAt,q.audioAt+4)].map(x=>x.toString(16).padStart(2,'0')).join('')}).join(' | '));
// 4) règle de la première crête (moteur.js) : part des racines où elle suit le relevé, au signe près de chaque piano
const src=fs.readFileSync(path.join(V,'moteur.js'),'utf8').match(/const CRF=[\s\S]*?return 0\}/)[0],Z=[];
for(const p of P.filter(p=>p.k.startsWith('EP'))){const e=tout.find(e=>/\.npno$/i.test(e.name)&&!/__MACOSX|\/\._/.test(e.name)&&e.name.split('/').pop().replace(/_/g,' ').startsWith(p.k+' ')),b=await R.corps(f,e),l=NordPiano.lire(b),x=await Pianos.ouvrir(await Pianos.extraire(l,l.tete,async s=>l.body.subarray(s.audioAt,s.audioAt+s.octets)));Z.push([p,x.z])}
const bilan=[];for(const F of[.1,.2,.3,.4,.5,.6,.8,1])for(const D of[.005,.01,.02,.03,.06]){const g=(0,eval)('(()=>{'+src.replace('CRF=.3',`CRF=${F}`).replace('CRD=.03',`CRD=${D}`)+';return crete})()');let ok=0,n=0;const faux=[];
  for(const[p,z]of Z){const l=p.s.map(([r,s])=>{let t=0;for(const q of z)if(q.r===r&&q.b!==2)t+=g(q);return[r,(t<0?-1:1)===(s?1:-1)]}),b=l.filter(x=>x[1]).length,inv=b<l.length-b;ok+=Math.max(b,l.length-b);n+=l.length;for(const[r,v]of l)if(v===inv)faux.push(p.k+' '+r)}
  bilan.push([ok/n,F,D,faux])}
bilan.sort((a,b)=>b[0]-a[0]);for(const[x,F,D,q]of bilan.slice(0,6))console.log('première crête, seuil',F,'durée',D,(x*100).toFixed(0)+' %','faux :',q.join(', ')||'aucun');
