// Every enemy and what makes it different. Change numbers here.
// m: which Blender model it uses. tint: a glow of colour over the model. solid: only heavy hits interrupt it.
// sp: its special attack. shape 0 circle, 1 arc, 2 line. at: from how far. w: warning time. dash: how long it rushes. rec: how long it rests after.
export const FOES={
 drowned:{name:'Drowned',hp:27,dmg:8,speed:2.2,turn:6,windup:.65,walk:1.15,size:1.02},
 reedback:{name:'Reedback',shield:true,hp:58,dmg:13,speed:1.7,turn:1.5,windup:.8,walk:1,size:1.1},
 wick:{name:'Wickthrower',hp:32,dmg:11,speed:2,turn:5,windup:1,walk:1.1,size:1.02,boom:true},
 netter:{name:'Netcaster',hp:34,dmg:7,speed:2,turn:5,windup:.75,walk:1.1,size:1.06,sp:{act:'net',at:8.2,min:2.6,w:.9,cd:[3.4,5],keep:[3.2,6.4]}},
 tidedead:{name:'Tidewalker',m:'drowned',tint:0x0f6a70,hp:28,dmg:9,speed:2.4,turn:6,windup:.6,walk:1.25,size:1.04},
 moorman:{name:'Moorman',hp:105,dmg:16,speed:1.55,turn:2.6,windup:1,walk:.95,size:1.16,solid:true,sp:{act:'arc',shape:1,at:3,r:3.5,half:1.3,w:1.05,cd:[1.3,2.1]}},
 crawler:{name:'Tidecrawler',hp:22,dmg:9,speed:3.1,turn:7,windup:.6,walk:1.5,size:1,sp:{act:'dash',shape:2,at:5,min:1.4,L:5.4,W:.6,w:.55,dash:.3,hop:.9,rec:.55,cd:[1.3,2.4]}},
 frozen:{name:'Frozen Founder',m:'drowned',tint:0x3a7fc0,hp:36,dmg:10,speed:1.75,turn:5,windup:.75,walk:.95,size:1.08},
 cragram:{name:'Crag Ram',hp:64,dmg:14,speed:2.5,turn:4,windup:.8,walk:1.2,size:1.12,solid:true,sp:{act:'dash',shape:2,at:8.5,min:2,L:10,W:.85,w:.85,dash:.52,push:1,rec:.8,cd:[2.2,3.6]}},
 quarrier:{name:'Quarrier',hp:74,dmg:14,speed:1.7,turn:4,windup:.85,walk:1,size:1.12,sp:{act:'rock',at:9.5,min:3.2,w:.95,cd:[2.8,4.4],alt:true}},
 stoker:{name:'Stoker',hp:52,dmg:12,speed:1.9,turn:3.4,windup:.8,walk:1.05,size:1.1,sp:{act:'flame',shape:1,at:3.8,r:4.5,half:.42,w:.8,cd:[2.4,3.6],rec:.5}},
 cinder:{name:'Cinderhound',hp:20,dmg:13,speed:4,turn:8,windup:.6,walk:1.6,size:1,boom:true,sp:{act:'boom',shape:0,at:1.7,r:2.5,w:.7,cd:[1,1]}},
 strawman:{name:'Stookman',hp:30,dmg:8,speed:3,turn:8,windup:.42,walk:1.5,size:1.06,quick:true,sleeps:true},
 fenhound:{name:'Fenhound',hp:27,dmg:11,speed:3.7,turn:7,windup:.6,walk:1.6,size:1.05,sp:{act:'dash',shape:2,at:7,min:1.6,L:8.4,W:.6,w:.6,dash:.42,rec:1,cd:[1.6,2.8]}},
 choir:{name:'Choir Dead',m:'drowned',tint:0x4a35b0,hp:29,dmg:10,speed:2.7,turn:7,windup:.55,walk:1.35,size:1.02},
 mourner:{name:'Mourner',hp:38,dmg:10,speed:1.9,turn:5,windup:1,walk:1,size:1.06,sp:{act:'dirge',at:9.5,min:0,w:1.05,cd:[3,4.6],keep:[5.5,8]}},
 pallbearer:{name:'Pallbearer',hp:130,dmg:19,speed:1.4,turn:2.2,windup:1.1,walk:.9,size:1.2,solid:true,sp:{act:'slam',shape:0,at:2.7,off:1.7,r:2.3,w:1.1,cd:[1.6,2.5]}},
 // ----- the northern road -----
 brine:{name:'Saltbound',hp:33,dmg:10,speed:2.3,turn:5,windup:.6,walk:1.15,size:1.05,sp:{act:'spikes',shape:2,at:6,min:2,L:6.4,W:.7,w:.85,cd:[3.6,5.6],rec:.5}},
 saltmaw:{name:'Saltmaw',hp:46,dmg:11,speed:2.7,turn:5,windup:.7,walk:1.35,size:1.1,sp:{act:'burrow',at:10,min:2.6,w:.4,cd:[2.6,4]}},
 bearer:{name:'Caravan Bearer',m:'pallbearer',tint:0x7a4a1c,hp:140,dmg:20,speed:1.45,turn:2.2,windup:1.1,walk:.9,size:1.24,solid:true,sp:{act:'slam',shape:0,at:2.7,off:1.7,r:2.4,w:1.1,cd:[1.6,2.5]}},
 sporeling:{name:'Sporeling',hp:30,dmg:9,speed:2,turn:6,windup:.65,walk:1.2,size:1.02,spore:true},
 gravemoth:{name:'Gravemoth',hp:24,dmg:10,speed:3.2,turn:8,windup:.55,walk:1.6,size:1,sp:{act:'dash',shape:2,at:7,min:1.6,L:7.6,W:.6,w:.55,dash:.4,rec:.7,cd:[1.6,3],keep:[3,5.5]}},
 rootback:{name:'Rootback',m:'reedback',tint:0x2a6a3a,hp:78,dmg:15,speed:1.8,turn:1.6,windup:.8,walk:1,size:1.16,shield:true},
 hookling:{name:'Hookling',hp:36,dmg:11,speed:2.4,turn:6,windup:.6,walk:1.2,size:1.03,sp:{act:'hook',shape:2,at:7.4,min:3,L:8.2,W:.5,w:.85,cd:[3.4,5.4],rec:.4}},
 redhound:{name:'Gutterhound',m:'fenhound',tint:0x9a1410,hp:32,dmg:12,speed:4,turn:8,windup:.6,walk:1.7,size:1.1,sp:{act:'dash',shape:2,at:7,min:1.6,L:7.6,W:.6,w:.5,dash:.38,rec:1,twice:true,cd:[1.6,2.8]}},
 flenser:{name:'Flenser',hp:150,dmg:18,speed:1.75,turn:2.8,windup:1,walk:.95,size:1.2,solid:true,sp:{act:'arc',shape:1,at:3,r:3.4,half:1.4,w:.95,twice:true,cd:[1.4,2.2]}}};
export const nameOf=k=>FOES[k]?.name||k,modelOf=k=>FOES[k]?.m||k;
