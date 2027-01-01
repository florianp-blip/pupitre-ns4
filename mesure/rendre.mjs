/* Joue les mêmes plans avec le moteur de Norrsken, sans navigateur, et écrit les mêmes fichiers que nord.py.
   node rendre.mjs DOSSIER_NORRSKEN backup.ns4b SORTIE plan.json... */
import fs from 'node:fs';import path from 'node:path';
const [V,bk,out,...plans]=process.argv.slice(2),SR=+process.env.SR||44100;
globalThis.sampleRate=SR;globalThis.AudioWorkletProcessor=class{constructor(){this.port={postMessage(){},onmessage:null}}};const P={};globalThis.registerProcessor=(n,c)=>P[n]=c;
for(const f of['npno.js','pianos.js','nsmp.js','reglages.js','moteur.js'])(0,eval)(fs.readFileSync(path.join(V,f),'utf8').replace(/\bMET=(-?[\d.]+);/,(_,d)=>`MET=${process.env.MET??d};`));
if(process.env.VOISIN){const c=P.norrsken.prototype.corde,d=+process.env.VOISIN;P.norrsken.prototype.corde=function(b,x,n,v){const i=x.rac.indexOf(x.km[n]),km=x.km.slice();km[n]=x.rac[Math.max(0,Math.min(x.rac.length-1,i+d))];return c.call(this,b,{...x,km},n,v,0)}}
if(process.env.MORCEAU==='tenue'){const c=P.norrsken.prototype.noteOn;P.norrsken.prototype.rel=function(){};P.norrsken.prototype.noteOn=function(...a){for(const v of this.v)v.on=false;return c.apply(this,a)}}
if(process.env.MORCEAU==='releve'){const c=P.norrsken.prototype.pianoN;P.norrsken.prototype.pianoN=function(v,L,a,n){if(v.rs)return c.call(this,v,L,a,n);const x=L.L.slice(a,a+n),y=L.R.slice(a,a+n);c.call(this,v,L,a,n);L.L.set(x,a);L.R.set(y,a)}}
const R=globalThis.Reg,f=await fs.openAsBlob(bk);f.name=path.basename(bk);const tout=await R.zip(f),nom=e=>e.name.split('/').pop().replace(/\.npno$/i,'').replace(/_/g,' ');
async function piano(n){const e=tout.find(e=>/\.npno$/i.test(e.name)&&!/__MACOSX|\/\._/.test(e.name)&&nom(e)===n);if(!e)throw Error('piano absent : '+n);const b=await R.corps(f,e),lib=NordPiano.lire(b),x=await Pianos.extraire(lib,lib.tete,async s=>lib.body.subarray(s.audioAt,s.audioAt+s.octets),null,+process.env.PLACE||undefined);return Pianos.ouvrir(x)}
let progs=null;const programme=async pos=>{if(!progs){const l=await R.lire([{name:f.name,size:f.size,slice:(a,b)=>f.slice(a,b)}]);progs=new Map(l.map(x=>[x.pos,x]))}return R.full(progs.get(pos))};
function wav(x,y){const n=x.length,b=Buffer.alloc(44+n*6);b.write('RIFF',0);b.writeUInt32LE(36+n*6,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(SR,24);b.writeUInt32LE(SR*6,28);b.writeUInt16LE(6,32);b.writeUInt16LE(24,34);b.write('data',36);b.writeUInt32LE(n*6,40);for(let i=0;i<n;i++)for(const[k,v]of[[0,x[i]],[3,y[i]]])b.writeIntLE(Math.max(-8388608,Math.min(8388607,Math.round(v*8388607))),44+i*6+k,3);return b}
fs.mkdirSync(out,{recursive:true});
for(const pl of plans){const plan=JSON.parse(fs.readFileSync(pl,'utf8'));let set=null,cle='';
  for(const t of plan.prises){if(process.env.SEUL&&!new RegExp(process.env.SEUL).test(t.id))continue;const m=new P.norrsken,send=(...l)=>l.forEach(d=>m.msg(d));
    const s=R.full({v:2,n:'mesure',p:{}});
    if(t.piano){if(cle!==t.piano){set=await piano(t.piano);cle=t.piano;if(process.env.INFOS){const x=set.x,l=k=>[...x[k]].slice(21,109).join(' ');console.log('##',t.piano,JSON.stringify(Object.fromEntries(['cl','de','ty','top','doux','b3','v','ch'].map(k=>[k,x[k]]))));for(const k of['km','ft','b1','b2','bk','bd','rk'])console.log(k,'(note 21 à 108)',l(k));console.log('racines',[...new Set(set.z.map(z=>z.r+'/'+z.b+'x'+set.z.filter(y=>y.r===z.r&&y.b===z.b).length))].join(' '));break}}const p=s.p[2];Object.assign(p,{on:1,vol:1,lib:t.piano,model:'u:'+t.piano,pvar:t.variation|0,uni:t.unisson|0,dync:t.dyn|0,touch:[2,0,1][t.toucher??1],reson:0,pno:0,eq:0,rv:0,dl:0,m1:0,m2:0,cp:0});const tb=(t.reglages||[]).filter(r=>r[0]==='piano.timbre').pop()?.[1],wt=Array.isArray(tb)?Math.floor((tb[0]+.5)*128/tb[1])>>4:0;p.timb=set.x.cl===4?wt:set.x.cl===2||set.x.cl===3?[0,1,4,2,3,5][wt%6]:[0,1,4,2][wt&3];
      if(process.env.VAR)p.pvar=+process.env.VAR;if(process.env.NU){p.timb=0;p.uni=0;set.x.de=0}
      send({t:'smp',id:'u:'+t.piano,z:set.z,x:structuredClone(set.x)})}
    if(t.norrsken){const p=s.p[t.norrsken.i];Object.assign(p,{on:1,vol:1,pan:.5,lfodst:4,vsrc:-1},t.norrsken.p)}
    s.p.forEach((p,i)=>send({t:'layer',i,p,m:{}}));send({t:'glob',k:'master',v:.8});
    const ev=t.notes.flatMap(n=>[[n.t,{t:'on',n:n.n,v:n.v/127}],[n.t+n.d,{t:'off',n:n.n}]]).concat((t.pedale||[]).map(p=>[p.t,{t:'sus',v:p.x/127}]),(t.rotor||[]).map(r=>[r[0],{t:'glob',k:'rot',v:r[1]}])).sort((a,b)=>a[0]-b[0]),dur=Math.max(...ev.map(e=>e[0]))+(t.queue??1.5),N=Math.ceil(dur*SR/128)*128,L=new Float32Array(N),Rr=new Float32Array(N);let j=0;
    for(let i=0;i<N;i+=128){while(j<ev.length&&ev[j][0]*SR<=i)send(ev[j++][1]);m.process([],[[L.subarray(i,i+128),Rr.subarray(i,i+128)]])}
    fs.writeFileSync(path.join(out,t.id+'.wav'),wav(L,Rr));let pic=0;for(const v of L)pic=Math.max(pic,Math.abs(v));fs.writeFileSync(path.join(out,t.id+'.json'),JSON.stringify({...t,debut:0,pic:+(20*Math.log10(pic+1e-9)).toFixed(1)}));console.log(t.id,'pic',(20*Math.log10(pic+1e-9)).toFixed(1))}}
