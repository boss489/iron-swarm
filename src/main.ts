import Phaser from 'phaser';
import {Warzone} from './game';
import {SaveStore} from './storage';
import {AudioSystem} from './audio';
import {UI} from './ui';
import './style.css';
async function boot(){const store=new SaveStore(),profile=await store.open(),audio=new AudioSystem();audio.sound=profile.settings.sound;audio.music=profile.settings.music;const ui=new UI(profile,store,audio);const scene=new Warzone(profile,audio,{ready:()=>ui.ready(scene),update:()=>ui.update(),level:c=>ui.levelUp(c),end:r=>void ui.results(r)});new Phaser.Game({type:Phaser.WEBGL,parent:'game',backgroundColor:'#121b20',pixelArt:true,antialias:false,roundPixels:true,scale:{mode:Phaser.Scale.RESIZE,width:window.innerWidth,height:window.innerHeight},render:{powerPreference:'high-performance',maxTextures:8,batchSize:4096},fps:{target:60,smoothStep:true},audio:{noAudio:true},scene:[scene]});if(import.meta.env.PROD&&'serviceWorker'in navigator)navigator.serviceWorker.register(import.meta.env.BASE_URL+'sw.js').catch(()=>ui.toast('오프라인 설치를 완료하지 못했습니다. 온라인으로 플레이할 수 있습니다.'))}
void boot().catch(error=>{document.getElementById('ui')!.innerHTML='<div class="loading"><h1>게임을 시작하지 못했습니다</h1><p>WebGL을 지원하는 브라우저에서 다시 열어 주세요.</p></div>';console.error(error)});
