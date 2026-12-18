export type Weapon = {id:string;name:string;tag:string;damage:number;rate:number;speed:number;mag:number;reload:number;spread:number;pellets:number;range:number;price:number;color:number;mode:string;sound:string;art:number;duration?:number};
export const WEAPONS:Weapon[] = [
 {id:'rifle',name:'AR-7 바스티온',tag:'돌격소총',damage:24,rate:.17,speed:850,mag:36,reload:1.6,spread:.045,pellets:1,range:600,price:0,color:0xffdb8a,mode:'bullet',sound:'rifle',art:0},
 {id:'smg',name:'S-12 베스퍼',tag:'기관단총',damage:15,rate:.085,speed:760,mag:48,reload:1.3,spread:.12,pellets:1,range:420,price:180,color:0xffd99a,mode:'bullet',sound:'smg',art:1},
 {id:'shotgun',name:'SG-8 브리처',tag:'산탄총',damage:22,rate:.7,speed:740,mag:8,reload:2,spread:.35,pellets:7,range:300,price:240,color:0xffbc69,mode:'bullet',sound:'shotgun',art:2},
 {id:'heavy',name:'MG-90 아이언레인',tag:'중기관총',damage:32,rate:.13,speed:900,mag:90,reload:3.1,spread:.07,pellets:1,range:650,price:480,color:0xffc76b,mode:'bullet',sound:'heavy',art:3},
 {id:'sniper',name:'SR-1 롱워치',tag:'저격소총',damage:210,rate:1.1,speed:1600,mag:6,reload:2.2,spread:0,pellets:1,range:1000,price:420,color:0xfff1cd,mode:'pierce',sound:'sniper',art:4},
 {id:'energy',name:'ER-6 펄스',tag:'에너지 소총',damage:48,rate:.28,speed:1000,mag:24,reload:1.5,spread:.015,pellets:1,range:700,price:620,color:0x73ffde,mode:'pierce',sound:'energy',art:5},
 {id:'plasma-rifle',name:'PR-4 오로라',tag:'플라즈마 라이플',damage:95,rate:.55,speed:400,mag:14,reload:2,spread:.03,pellets:1,range:650,price:880,color:0xad8bff,mode:'plasma',sound:'plasma',art:6},
 {id:'gatling',name:'G-600 허리케인',tag:'개틀링건',damage:23,rate:.045,speed:1000,mag:999,reload:1,spread:.12,pellets:1,range:700,price:0,color:0xffd481,mode:'bullet',sound:'gatling',art:7,duration:28},
 {id:'flame',name:'F-9 헬브레스',tag:'화염방사기',damage:18,rate:.09,speed:280,mag:999,reload:1,spread:.5,pellets:1,range:220,price:0,color:0xffa445,mode:'flame',sound:'flame',art:8,duration:26},
 {id:'grenade',name:'GL-6 어스셰이커',tag:'유탄발사기',damage:155,rate:.65,speed:330,mag:999,reload:1,spread:.05,pellets:1,range:500,price:0,color:0xffbb56,mode:'grenade',sound:'grenade',art:9,duration:25},
 {id:'rail',name:'R-1 호라이즌',tag:'레일건',damage:240,rate:.85,speed:2200,mag:999,reload:1,spread:0,pellets:1,range:1000,price:0,color:0x9cfff5,mode:'rail',sound:'rail',art:10,duration:24},
 {id:'electric',name:'T-7 아크',tag:'전기총',damage:85,rate:.4,speed:1000,mag:999,reload:1,spread:0,pellets:1,range:500,price:0,color:0xaaa8ff,mode:'electric',sound:'electric',art:11,duration:26},
 {id:'missile',name:'M-4 스카이폴',tag:'미사일 런처',damage:140,rate:.85,speed:390,mag:999,reload:1,spread:.3,pellets:3,range:850,price:0,color:0xffb076,mode:'missile',sound:'missile',art:12,duration:24},
 {id:'plasma',name:'PC-8 노바',tag:'플라즈마 캐논',damage:220,rate:1,speed:270,mag:999,reload:1,spread:0,pellets:1,range:700,price:0,color:0xb8a0ff,mode:'plasma',sound:'plasma',art:13,duration:25},
 {id:'orbital',name:'OD-1 헤븐폴',tag:'궤도 폭격',damage:310,rate:2.2,speed:1,mag:999,reload:1,spread:0,pellets:1,range:800,price:0,color:0xffa267,mode:'orbital',sound:'siren',art:14,duration:25}
];
export const ENEMIES = [
 {name:'군집충',hp:40,speed:66,radius:13,scale:.72,xp:2,damage:8},
 {name:'절단충',hp:62,speed:109,radius:14,scale:.85,xp:3,damage:12},
 {name:'돌격충',hp:175,speed:53,radius:23,scale:1.22,xp:6,damage:19},
 {name:'산성충',hp:100,speed:39,radius:20,scale:1.1,xp:5,damage:10},
 {name:'자폭충',hp:65,speed:82,radius:19,scale:1.03,xp:4,damage:28},
 {name:'중갑충',hp:650,speed:34,radius:34,scale:1.9,xp:14,damage:24},
 {name:'비행충',hp:60,speed:112,radius:13,scale:.9,xp:4,damage:10},
 {name:'땅굴충',hp:110,speed:90,radius:18,scale:1.1,xp:5,damage:14},
 {name:'번식충',hp:420,speed:29,radius:29,scale:1.65,xp:12,damage:15},
 {name:'돌연변이',hp:900,speed:71,radius:28,scale:1.65,xp:25,damage:22}
];
export const STAGES = [
 {name:'잿빛 전초기지',sub:'ASHFALL OUTPOST',biome:'사막 군사기지',boss:'DREAD CARAPACE',color:0xffffff,hazard:'불타는 잔해',intro:'잿빛 모래 아래에서, 군락이 깨어난다.'},
 {name:'고요한 폐허',sub:'SILENT DISTRICT',biome:'폐허 도시',boss:'ACID WIDOW',color:0x9ea8b2,hazard:'산성 웅덩이',intro:'버려진 도시. 아직 끝나지 않은 교전.'},
 {name:'녹색 침식',sub:'VERDANT DECAY',biome:'감염된 정글',boss:'THOUSAND FANGS',color:0x9fb486,hazard:'포자 군락',intro:'나무 사이의 움직임을 믿지 마라.'},
 {name:'격리 구역',sub:'SECTOR ZERO',biome:'지하 연구소',boss:'ABERRANT PRIME',color:0x95b3b9,hazard:'전기 방전',intro:'인류가 만든 실수는 아직 살아 있다.'},
 {name:'붉은 단층',sub:'EMBER FAULT',biome:'화산 지대',boss:'CINDER TITAN',color:0xd69b82,hazard:'화산 분출',intro:'지면도, 적도, 모든 것이 타오른다.'},
 {name:'백색 침묵',sub:'WHITEOUT BASE',biome:'빙하 기지',boss:'FROST MAW',color:0xb5d1e1,hazard:'빙결 지대',intro:'얼음 아래서 들려오는 마지막 신호.'},
 {name:'심연의 맥박',sub:'HOLLOW EARTH',biome:'지하 군락',boss:'BURROW LORD',color:0xb499bd,hazard:'땅굴 기습',intro:'여기는 그들의 땅이다.'},
 {name:'추락하는 별',sub:'FALLING ORBIT',biome:'우주 정거장',boss:'SKY TYRANT',color:0xa4b3c7,hazard:'비행충 강습',intro:'지원 요청은 닿지 않는다.'},
 {name:'감염된 방주',sub:'ROTTEN ARK',biome:'감염된 모선',boss:'HIVE WARDEN',color:0xba94a1,hazard:'군락 증식',intro:'함선 전체가 하나의 생명체가 되었다.'},
 {name:'마지막 군락',sub:'HEART OF THE SWARM',biome:'여왕의 둥지',boss:'THE LAST QUEEN',color:0xc58ea8,hazard:'복합 폭격',intro:'오늘, 이 전쟁을 끝낸다.'}
];
export type Upgrade = {id:string;name:string;desc:string;rarity:number;icon:string};
export const UPGRADES:Upgrade[] = [
 ['damage','고밀도 탄두','공격력 +15%',0,'ATK'],['rate','가속 노리쇠','연사 속도 +12%',0,'RPM'],['speed','기동 액추에이터','이동 속도 +10%',0,'MOV'],['hp','복합 장갑','최대 체력 +20% · 체력 회복',0,'HP'],['reload','전술 재장전','재장전 시간 −20%',0,'RLD'],['crit','정밀 조준','치명타 확률 +5%p',0,'CRT'],['xp','전장 분석기','경험치 획득량 +15%',0,'EXP'],
 ['multi','분열 탄두','추가 탄환 +1',1,'×2'],['pierce','관통 탄두','추가 관통 +1',1,'PEN'],['bounce','도탄 제어','탄환이 다른 적에게 튕김',1,'RICO'],['explosive','폭발 탄두','직격 후 주변 폭발',1,'HE'],['fire','소이 탄두','피격 적에게 지속 화염 피해',1,'FIRE'],['ice','극저온 탄두','적 이동 속도 40% 감소',1,'ICE'],['shock','전도 탄두','전류가 주변 적에게 전달',1,'ARC'],['leech','생체 회수','20회 처치마다 체력 회복',1,'BIO'],
 ['drone','공격 드론','궤도를 돌며 자동 사격',2,'UAV'],['shield','전기 방어막','근접 적에게 주기적 방전',2,'EMP'],['missiles','지원 미사일','주기적으로 유도탄 발사',2,'MSL'],['mines','후방 지뢰','이동 경로에 지뢰 설치',2,'MINE'],['airstrike','공중 지원','주기적으로 폭격 지원',2,'AIR'],['turret','자동 포탑','주변에 기관총 포탑 설치',2,'SEN'],
 ['infinite','끊이지 않는 탄막','탄창이 소모되지 않음',3,'∞'],['dual','쌍수 중기관총','모든 공격에 탄환 +2',3,'DUAL'],['nova','전방위 사격','주기적으로 16방향 탄막',3,'NOVA'],['chain','연쇄 폭발','처치한 적이 주변에 폭발',3,'CHAIN'],['laser','궤도 위성 레이저','주기적인 관통 레이저',3,'LAS'],['nuke','전술 핵폭격','주기적으로 전장 전체 타격',3,'NUKE']
].map(([id,name,desc,rarity,icon])=>({id,name,desc,rarity,icon} as Upgrade));
export const RARITIES=['STANDARD','RARE','EPIC','LEGENDARY'];
export const GEAR=[
 {id:'armor',name:'중장갑 강화복',desc:'레벨당 최대 체력 +18',price:130,icon:'ARM'},
 {id:'damage',name:'탄도 보정기',desc:'레벨당 무기 피해 +8%',price:160,icon:'ATK'},
 {id:'magnet',name:'경험치 자석',desc:'레벨당 회수 반경 +25%',price:110,icon:'MAG'},
 {id:'shield',name:'방어막 발생기',desc:'레벨당 보호막 +20 · 전투 중 재생',price:190,icon:'SHD'},
 {id:'regen',name:'자동 회복 장치',desc:'레벨당 10초마다 체력 +2',price:170,icon:'MED'},
 {id:'drone',name:'정찰 공격 드론',desc:'출격 시 공격 드론 제공',price:380,icon:'UAV'},
 {id:'mobility',name:'기동형 서보',desc:'레벨당 이동 속도 +4%',price:150,icon:'MOV'},
 {id:'reflect',name:'반응형 장갑',desc:'피격 시 레벨당 20 피해 반사',price:180,icon:'RET'}
];
export const SUPPLIES=[{id:'medkit',name:'응급 키트',desc:'체력이 낮을 때 자동으로 60 회복',price:65},{id:'repair',name:'장비 수리 키트',desc:'탑승 시 전차 내구도 +120',price:75},{id:'tank',name:'전차 호출권',desc:'전투 시작 20초 후 장비 조기 투하',price:200},{id:'bomb',name:'공중 지원권',desc:'출격 시 수류탄 피해 +50%',price:85}];
export const ACHIEVEMENTS=[{id:'first',name:'첫 교전',desc:'누적 100마리 처치',goal:100,reward:150},{id:'veteran',name:'군단 파괴자',desc:'누적 1,000마리 처치',goal:1000,reward:350},{id:'ace',name:'철의 폭풍',desc:'누적 5,000마리 처치',goal:5000,reward:1000}];
