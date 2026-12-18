export type Position={x:number;y:number};
export const clamp=(n:number,a:number,b:number)=>Math.max(a,Math.min(b,n));
export const distanceSq=(a:Position,b:Position)=>(a.x-b.x)**2+(a.y-b.y)**2;
export function segmentDistanceSq(px:number,py:number,ax:number,ay:number,bx:number,by:number){
 const dx=bx-ax,dy=by-ay,t=clamp(((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy||1),0,1);return (px-ax-t*dx)**2+(py-ay-t*dy)**2;
}
export function direction(a:number,n=8){return (Math.round(a/(Math.PI*2)*n)+n)%n}
export function seeded(seed:number){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)|0;return (seed>>>0)/4294967296}}
export class SpatialGrid<T extends Position>{
 cells=new Map<number,T[]>(); used:T[][]=[]; spare:T[][]=[]; size:number;
 constructor(size=72){this.size=size}
 key(x:number,y:number){return (Math.floor(x/this.size)+128)*1024+Math.floor(y/this.size)+128}
 clear(){for(const c of this.used){c.length=0;this.spare.push(c)}this.used.length=0;this.cells.clear()}
 insert(o:T){const k=this.key(o.x,o.y);let c=this.cells.get(k);if(!c){c=this.spare.pop()||[];this.used.push(c);this.cells.set(k,c)}c.push(o)}
 query(x:number,y:number,r:number,fn:(o:T)=>void){const s=this.size;for(let i=Math.floor((x-r)/s);i<=Math.floor((x+r)/s);i++)for(let j=Math.floor((y-r)/s);j<=Math.floor((y+r)/s);j++){const c=this.cells.get((i+128)*1024+j+128);if(c)for(let k=0;k<c.length;k++)fn(c[k])}}
}
export class Pool<T extends {active:boolean}>{items:T[]=[];free:T[]=[];factory:()=>T;max:number;constructor(factory:()=>T,max:number){this.factory=factory;this.max=max}take(){let o=this.free.pop();if(!o){if(this.items.length>=this.max)return;this.items.push(o=this.factory())}o.active=true;return o}release(o:T){if(!o.active)return;o.active=false;this.free.push(o)}reset(){for(const o of this.items)this.release(o)}}
export function rewardFor(kills:number,time:number,won:boolean,stage:number){return Math.floor(kills*.65+time*.35+(won?350+stage*90:0))}
export function costFor(base:number,level:number){return Math.round(base*(1+level*.65))}
