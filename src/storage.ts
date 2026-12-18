import {WEAPONS,GEAR,SUPPLIES} from './data.ts';
export type Profile={version:1;credits:number;weapon:string;owned:string[];levels:Record<string,number>;gear:Record<string,number>;enabled:Record<string,boolean>;supplies:Record<string,number>;stage:number;unlocked:number;kills:number;runs:number;wins:number;claimed:string[];settings:{sound:boolean;music:boolean;shake:boolean;quality:string};lastResults:string[]};
export const freshProfile=():Profile=>({version:1,credits:250,weapon:'rifle',owned:['rifle'],levels:{},gear:{},enabled:{},supplies:{},stage:0,unlocked:0,kills:0,runs:0,wins:0,claimed:[],settings:{sound:true,music:true,shake:true,quality:'auto'},lastResults:[]});
const finite=(v:unknown,d=0)=>typeof v==='number'&&Number.isFinite(v)&&v>=0?Math.floor(v):d;
export function validateProfile(value:unknown):Profile{
 const p=freshProfile();if(!value||typeof value!=='object')return p;const v=value as Partial<Profile>;
 p.credits=finite(v.credits,250);p.kills=finite(v.kills);p.runs=finite(v.runs);p.wins=finite(v.wins);p.unlocked=Math.min(9,finite(v.unlocked));p.stage=Math.min(p.unlocked,finite(v.stage));
 const ids=WEAPONS.filter(w=>!w.duration).map(w=>w.id);p.owned=Array.isArray(v.owned)?[...new Set(['rifle',...v.owned.filter(id=>ids.includes(id))])]:['rifle'];p.weapon=p.owned.includes(v.weapon||'')?v.weapon!:'rifle';
 for(const key of ['levels','gear','supplies'] as const){const source=v[key];if(source&&typeof source==='object')for(const [k,n] of Object.entries(source)){const valid=key==='levels'?ids.includes(k):key==='gear'?GEAR.some(g=>g.id===k):SUPPLIES.some(g=>g.id===k);if(valid)p[key][k]=Math.min(key==='supplies'?99:10,finite(n))}}
 if(v.enabled&&typeof v.enabled==='object')for(const g of GEAR)p.enabled[g.id]=v.enabled[g.id]!==false;
 if(v.settings){for(const k of ['sound','music','shake'] as const)if(typeof v.settings[k]==='boolean')p.settings[k]=v.settings[k];if(['auto','high','low'].includes(v.settings.quality))p.settings.quality=v.settings.quality}
 p.claimed=Array.isArray(v.claimed)?v.claimed.filter(s=>typeof s==='string').slice(0,50):[];p.lastResults=Array.isArray(v.lastResults)?v.lastResults.filter(s=>typeof s==='string').slice(-20):[];return p;
}
export class SaveStore{
 db?:IDBDatabase;temporary=false;fallback=false;
 async open(){try{this.db=await new Promise<IDBDatabase>((resolve,reject)=>{const r=indexedDB.open('iron-swarm-v1',1);r.onupgradeneeded=()=>r.result.createObjectStore('profile');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error)});const value=await new Promise((resolve,reject)=>{const r=this.db!.transaction('profile').objectStore('profile').get('commander');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error)});return validateProfile(value)}catch{this.fallback=true;try{return validateProfile(JSON.parse(localStorage.getItem('iron-swarm-profile')||'null'))}catch{this.temporary=true;return freshProfile()}}}
 async save(profile:Profile){const clean=validateProfile(profile);if(this.db){await new Promise<void>((resolve,reject)=>{const tx=this.db!.transaction('profile','readwrite');tx.objectStore('profile').put(clean,'commander');tx.oncomplete=()=>resolve();tx.onerror=()=>reject(tx.error);tx.onabort=()=>reject(tx.error||new Error('저장 취소'))});return}try{localStorage.setItem('iron-swarm-profile',JSON.stringify(clean));this.temporary=false}catch{this.temporary=true;throw new Error('브라우저 저장 공간을 사용할 수 없습니다.')}}
}
