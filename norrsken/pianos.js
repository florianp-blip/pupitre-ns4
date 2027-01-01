/* Norrsken : pianos du Nord (.npno). Garde les notes telles qu'elles sont dans le fichier, encore compressées,
   et les déplie seulement quand un programme s'en sert. Toutes les forces de frappe sont gardées tant que la mémoire le permet.
   Le décodage vient de npno.js (drawbar, BSD 3). Le sens des champs a été établi d'après drawbar et la documentation de nd-matrix-1,
   puis réglé d'après des enregistrements du Nord Stage 4 de Florian. */
(()=>{
const u16=(b,o)=>b[o]<<8|b[o+1],i16=(b,o)=>(u16(b,o)^0x8000)-0x8000,u32=(b,o)=>(u16(b,o)*65536+u16(b,o+2))>>>0,i8=(b,o)=>(b[o]^0x80)-0x80;
const TABLE=0x732,FICHE=118,MOTS=511,UNI=0x800000;
const PLEIN=128*1024*1024; // place qu'un piano déplié peut prendre, en octets
/* nombre d'images utiles d'une note : jusqu'à la fin de sa boucle, ou 16 secondes */
const utile=s=>s.loop?Math.min(s.frames,s.loop.start+s.loop.length+4):Math.min(s.frames,35002*16);
/* choisit les notes à garder : frappes (banque 0) et bruits de relâche (banque 2) */
function tri(lib,plein=PLEIN){
  const ch=lib.channels,par=new Map;let total=0;
  lib.strokes.forEach((s,i)=>{if(s.bank!==0&&s.bank!==2)return;const p={i,s,t:s.threshold,c:s.layer,o:utile(s)*ch*2};total+=p.o;const k=s.bank*128+s.root;let l=par.get(k);if(!l)par.set(k,l=[]);l.push(p)});
  // ancien format (5.x) : le seuil se déduit des deux frappes voisines, sur une échelle cinq fois plus grosse
  for(const l of par.values()){if(lib.version!==6){l.sort((a,b)=>a.c-b.c);l.forEach((p,j)=>p.t=j?Math.min(200,(l[j-1].c+p.c)*5>>1):0)}l.sort((a,b)=>a.t-b.t)}
  // trop gros : retirer d'abord les forces les plus proches de leurs voisines
  while(total>plein){let best=null,bc=1e9;for(const l of par.values())for(let j=1;j<l.length-1;j++){const c=(l[j+1].t-l[j-1].t)/Math.sqrt(l[j].o);if(c<bc&&l.length>3){bc=c;best=[l,j]}}if(!best)break;const[l,j]=best;l[j+1].t=(l[j].t+l[j+1].t)>>1;total-=l[j].o;l.splice(j,1)}
  return[...par.values()].flat()}
/* combien de blocs lire pour couvrir ces images */
function blocs(raw,s,ch,n){const B=MOTS*2*ch;let f=0;for(let k=0;k<s.blocks;k++){const w=u16(raw,k*B)&31;if(!w)return s.blocks;f+=Math.floor(8*(B-2)/(w*ch))-64;if(f>=n+64)return k+1}return s.blocks}
/* ce qu'on range dans la mémoire du navigateur */
async function extraire(lib,tete,lireNote,pas,plein){const l=tri(lib,plein),ch=lib.channels,notes=[];let octets=tete.length,deplie=0;for(let k=0;k<l.length;k++){const{i,s,t}=l[k];if(pas)await pas(k+1,l.length);const raw=await lireNote(s),n=blocs(raw,s,ch,utile(s)),o=raw.slice(0,n*MOTS*2*ch);octets+=o.length;deplie+=utile(s)*ch*2;notes.push({i,t,b:n,o})}return{f:2,tete:tete.slice(),notes,octets,deplie}}
/* déplie une note : largeur et ordre de prédiction changent à chaque bloc de 1022 octets par voie */
function deplie(raw,s,ch,nb,frames){
  const B=MOTS*2*ch,out=[new Int16Array(frames)];if(ch>1)out.push(new Int16Array(frames));const H=[0,1].map(c=>{const a=s.seeds[c];return[a[3],a[2],a[1],a[0]]});let pos=0;
  for(let k=0;k<nb&&pos<frames;k++){const at=k*B,w0=u16(raw,at),w=w0&31,or=w0>>5&7;if(w<1||w>16||or>4)throw Error('bloc de piano illisible');
    const nf=Math.floor(8*(B-2)/(w*ch)),a=nf-64,mask=w===16?0xffff:(1<<w)-1,half=1<<(w-1),full=1<<w;let p=at+2,res=0,held=0;const n=Math.min(a,frames-pos);
    for(let f=0;f<a;f++)for(let c=0;c<ch;c++){if(held<w){res=(res|(raw[p]<<8|raw[p+1])<<held)>>>0;p+=2;held+=16}let v=res&mask;res>>>=w;held-=w;if(v>=half)v-=full;const h=H[c];
      switch(or){case 1:v+=h[0];break;case 2:v+=2*h[0]-h[1];break;case 3:v+=3*h[0]-3*h[1]+h[2];break;case 4:v+=4*h[0]-6*h[1]+4*h[2]-h[3]}
      h[3]=h[2];h[2]=h[1];h[1]=h[0];h[0]=v;if(f<n)out[c][pos+f]=v>32767?32767:v<-32768?-32768:v}
    pos+=n}
  if(pos<frames)throw Error('note de piano incomplète');return out}
/* fiche du piano entier : ce que le moteur doit savoir en plus des notes */
function infos(b,lib){const t=(o,f=i8)=>Array.from({length:128},(_,k)=>f(b,o+k)),oct=(x,o)=>x[o],v6=lib.version===6;
  return{f:2,cl:v6?b[0x18]:0,de:v6?b[0x89]:0,b3:i8(b,0x40c),b1:t(0x10c),b2:t(0x38c),bk:t(0x28c),bd:t(0x5a2),ft:t(0x18c),rk:t(0x20c,oct),ty:v6?b[0x49c]:0,top:b[0x40d]||128,doux:v6&&b[0x410]===1,km:t(0x8c,oct),ch:lib.channels,v:lib.version}}
function fiche(s,rec,t,v6,sr){const e=[];for(let k=0;k<14;k++)e.push((UNI-u32(rec,0x36+4*k))*.0224);const pente=x=>x>=0&&x<400?x:0;
  return{r:s.root,b:s.bank,t,a:v6?s.trim:s.trim*10,sr,ls:0,le:0,e:e.map(pente),f:pente((UNI-u32(rec,0x2e))*.0224),c:rec[0x72],cd:rec[0x73],p5:rec[5]}}
/* déplie tout un piano rangé ; rend { z, x } pour le moteur */
async function ouvrir(x,pas){const lib=NordPiano.repertoire(x.tete),b=x.tete,v6=lib.version===6,z=[];let t0=performance.now();
  for(const q of x.notes){const s=lib.strokes[q.i],n=utile(s),a=deplie(q.o,s,lib.channels,q.b,n),rec=b.subarray(TABLE+q.i*FICHE,TABLE+(q.i+1)*FICHE),y=fiche(s,rec,q.t,v6,NordPiano.RATE);y.l=a[0];y.rr=a[1]||null;
    if(s.loop&&s.loop.start+s.loop.length<=n&&s.loop.length>32){y.ls=s.loop.start;y.le=s.loop.start+s.loop.length}z.push(y);if(pas&&performance.now()-t0>24){await pas();t0=performance.now()}}
  return{z,x:infos(b,lib)}}
globalThis.Pianos={tri,extraire,ouvrir,deplie,infos,utile,PLEIN};
})();
