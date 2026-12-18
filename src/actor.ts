import Phaser from 'phaser';
import {direction} from './core';
export class Soldier{
 scene:Phaser.Scene;container:Phaser.GameObjects.Container;parts:Record<string,Phaser.GameObjects.Image>={};shadow:Phaser.GameObjects.Image;
 constructor(scene:Phaser.Scene,x:number,y:number){this.scene=scene;this.shadow=scene.add.image(x,y,'fx','shadow').setScale(.57);this.container=scene.add.container(x,y);for(const key of ['legs','pack','torso','head','visor','gun']){const texture=key==='gun'?'weapons':'soldier';const frame=key==='legs'?'legs-2-0':key==='gun'?'gun-0-2':`${key}-4`;const im=scene.add.image(0,0,texture,frame).setOrigin(.5,.75);this.parts[key]=im;this.container.add(im)}}
 update(x:number,y:number,moveAngle:number,aim:number,t:number,moving:boolean,gun:number,recoil=0,reload=0,dodge=0){
  const d=direction(aim,16),legDir=direction(moveAngle,8),f=moving?Math.floor(t*(dodge>0?24:12))%8:0,bob=moving?Math.sin(t*24)*1.3:Math.sin(t*3)*.65;
  this.container.setPosition(x,y).setDepth(y+80);this.shadow.setPosition(x,y+2).setDepth(y-1);this.parts.legs.setFrame(`legs-${legDir}-${f}`);
  for(const key of ['pack','torso','head','visor'])this.parts[key].setFrame(`${key}-${d}`).setY(bob);
  this.parts.gun.setFrame(`gun-${gun}-${d}`).setPosition(-Math.cos(aim)*recoil*5,bob-Math.sin(aim)*recoil*4+Math.sin(reload*Math.PI)*6);
  this.parts.head.setY(bob-recoil);this.parts.torso.setX(-Math.cos(aim)*recoil*2);this.parts.visor.setAlpha(.8+Math.sin(t*5)*.2);
  const back=Math.sin(aim)<-.25;const order=back?['legs','gun','torso','head','visor','pack']:['legs','pack','torso','head','visor','gun'];for(const key of order)this.container.bringToTop(this.parts[key]);
  this.container.setScale(1,dodge>0?.74:1);
 }
 visible(value:boolean){this.container.setVisible(value);this.shadow.setVisible(value)}
 destroy(){this.container.destroy();this.shadow.destroy()}
}
export class VehicleArt{
 hull:Phaser.GameObjects.Image;turret:Phaser.GameObjects.Image;shadow:Phaser.GameObjects.Image;
 constructor(scene:Phaser.Scene){this.shadow=scene.add.image(0,0,'fx','shadow').setScale(1.8);this.hull=scene.add.image(0,0,'vehicles','hull-0-0').setOrigin(.5,102/160);this.turret=scene.add.image(0,0,'vehicles','turret-0').setOrigin(.5,102/160)}
 update(x:number,y:number,move:number,aim:number,t:number,moving:boolean,type:number,recoil:number){this.shadow.setPosition(x,y+5).setDepth(y);this.hull.setPosition(x,y).setDepth(y+80).setFrame(type===1?`mech-${direction(move)}-${moving?Math.floor(t*10)%8:0}`:`hull-${direction(move)}-${moving?Math.floor(t*16)%4:0}`).setScale(type===2?.85:1).setTint(type===3?0xd8b099:0xffffff);this.turret.setVisible(type!==1).setPosition(x-Math.cos(aim)*recoil*7,y-Math.sin(aim)*recoil*7).setDepth(y+81).setFrame(`turret-${direction(aim,16)}`).setScale(type===2?.85:1)}
 visible(v:boolean){this.hull.setVisible(v);this.turret.setVisible(v);this.shadow.setVisible(v)}
 destroy(){this.hull.destroy();this.turret.destroy();this.shadow.destroy()}
}
