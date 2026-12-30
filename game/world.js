// Gravetoll's world: areas, bosses, gear and story. Change numbers and words here.
// mob: who walks there (kind: how common). sp: who guards the bells and chests
export const AREAS=[
 {id:'stilt',name:'Stiltmere',kind:'Village',x:11.2,y:60.0,theme:'stilt',lv:1,mob:{drowned:4,netter:2},sp:['reedback','netter'],boss:'thatch',
  text:'A fishing village on wooden legs. Its bell cracked first, and the lake gave everyone back.',first:['bogiron'],pool:['eelbone','eeltooth'],props:[9,5]},
 {id:'causeway',name:'Drowned Causeway',kind:'Sea road',x:34.5,y:37.6,theme:'causeway',lv:1.2,mob:{tidedead:3,crawler:4},sp:['moorman'],boss:'ferryman',
  text:'The only road across the deep fen, between islands full of wrecks. The Ferryman still collects a fare from everyone who uses it.',first:['hook','coin'],pool:['tide','anchor'],props:[6,5]},
 {id:'crag',name:'Bellfounder’s Crag',kind:'Mountain',x:16.2,y:29,theme:'crag',lv:1.3,mob:{frozen:4,cragram:3},sp:['quarrier'],boss:'hask',
  text:'The mountain where the great bells were cast. The founders are still at work, and nobody has told them to stop.',first:['pick'],pool:['ramskull','frostcloak'],props:[8,4]},
 {id:'works',name:'Lamp-oil Works',kind:'Foundry',x:55.5,y:57.9,theme:'works',lv:1.4,mob:{cinder:3,wick:3,stoker:2},sp:['stoker'],boss:'wickmother',
  text:'Vats of burning oil and nobody left to tend them. Every jar here explodes, so choose where you stand.',first:['maul','crown'],pool:['waxhide','ember','wickstub'],props:[4,11]},
 {id:'reeds',name:'Whispering Reeds',kind:'Farmland',x:69.3,y:34.1,theme:'reeds',lv:1.65,mob:{strawman:4,fenhound:3},sp:['fenhound','strawman'],boss:'tithe',
  text:'Paths cut through reeds taller than a house. Some of the scarecrows move. Two brothers once gathered the tithe here, and they still do.',first:['tithe','shroud'],pool:['salt','scythe','sackhood'],props:[8,5]},
 {id:'chapel',name:'Sunken Chapel',kind:'Dungeon',x:88.8,y:56.8,theme:'chapel',lv:1.9,mob:{choir:4,mourner:2,pallbearer:1},sp:['pallbearer','mourner'],boss:'crail',
  text:'Crypts and corridors under the first bell. Sexton Crail buried the whole marsh from here, and now guards what is left of it.',first:['spade','visor'],pool:['gravepl'],hard:['tollham'],props:[10,4]}];
export const LINKS=[['stilt','causeway'],['causeway','crag'],['causeway','works'],['works','reeds'],['reeds','chapel']];
export const BOSSES={
 thatch:{name:'Old Thatch',title:'Keeper of the Stiltmere gate',k:'reedback',size:1.75,hp:1150,dmg:13,speed:2.1,rad:.75,moves:['slam','charge','sweep'],tint:0x6a5a20},
 ferryman:{name:'The Ferryman',title:'Noll, who takes every fare',glb:'ferryman',size:1.55,hp:2200,dmg:16,speed:2.5,rad:.7,moves:['sweep','hook','rings','slam','call'],pal:[0x7dffe0,0xc8fff4,0x2f8f86]},
 hask:{name:'Hask, the Quarrymaster',title:'Who forged the five hammers',k:'quarrier',size:1.95,hp:2300,dmg:17,speed:2.2,rad:.85,moves:['slam','lob','sweep','charge','rings'],tint:0x2a4a6a,lob:'rock',pal:[0x9fd8ff,0xe8f6ff,0x3f6a9a]},
 wickmother:{name:'The Wickmother',title:'Odile, who lit the way',glb:'wickmother',size:1.5,hp:2400,dmg:17,speed:1.8,rad:1.05,moves:['lob','slam','sweep','firering','call'],pal:[0xff7a2a,0xffc46a,0xffe9b0]},
 tithe:{name:'The Tithe Brothers',title:'Two hands, one purse',k:'drowned',pair:true,size:1.7,hp:1700,dmg:18,speed:3.1,rad:.6,moves:['slam','charge','sweep','charge'],tint:0x3a1a4a},
 crail:{name:'Sexton Crail',title:'Who cracked the bells',glb:'crail',size:1.6,hp:3200,dmg:17,speed:2.2,rad:1,moves:['slam','sweep','graves','charge','toll'],phases:true,pal:[0xff7a2a,0xffc46a,0x8a9098]}};
export const SLOTS=[['weapon','Weapon'],['mask','Mask'],['plate','Armor'],['mantle','Cloak'],['charm','Charm']];
// weapon: dmg is damage per hit, rate is swing speed, reach is added range
export const ITEMS={
 staff:{slot:'weapon',name:'Bare staff',dmg:6,rate:1.1,reach:0,text:'What is left when the blade comes off.',hidden:true},
 glaive:{slot:'weapon',name:'Bell-bronze Glaive',dmg:10,rate:1,reach:0,perk:'skills',text:'Skills deal 15% more damage.',lore:'Cast by Maren from the first broken bell.'},
 hook:{slot:'weapon',name:"Ferryman's Hook",dmg:9.5,rate:1.05,reach:.8,perk:'pull',text:'Long reach. Hits drag enemies toward you.',lore:'It has pulled more people under than out.'},
 maul:{slot:'weapon',name:'Wickmaul',dmg:13,rate:.86,reach:.1,perk:'burn',text:'Hits set enemies on fire.',lore:'The lamp inside has never gone out.'},
 tithe:{slot:'weapon',name:'Tithe Blade',dmg:9,rate:1.38,reach:-.1,perk:'leech',text:'Very fast. Each kill heals 1 health.',lore:'One tenth of everything, taken at the neck.'},
 spade:{slot:'weapon',name:"Sexton's Spade",dmg:16,rate:.78,reach:.3,perk:'launch',text:'Slow and heavy. Every third and fourth hit throws enemies.',lore:'It dug four hundred graves, all of them by hand.'},
 tollham:{slot:'weapon',name:'Tollhammer',dmg:19,rate:.7,reach:.1,perk:'quake',text:'The last hit of a combo rings the ground around you.',lore:'A whole bell on a pole. Subtlety was never the plan.'},
 anchor:{slot:'weapon',name:'Wreck Anchor',dmg:17,rate:.74,reach:.4,perk:'quake',text:'Slow. The last hit of a combo shakes the ground around you.',lore:'It held a ship in place for a hundred years, long after the ship was gone.'},
 pick:{slot:'weapon',name:"Quarryman's Pick",dmg:12.5,rate:.95,reach:0,perk:'launch',text:'Every third and fourth hit throws enemies.',lore:'It broke the stone that the first bell was cast in.'},
 scythe:{slot:'weapon',name:'Harvest Scythe',dmg:10.5,rate:1.12,reach:.7,perk:'leech',text:'Wide and quick. Each kill heals 1 health.',lore:'The last harvest was not grain.'},
 tollmask:{slot:'mask',name:"Ringer's Mask",text:'Fury fills 15% faster.',fury:1.15,lore:'Every apprentice of the Toll wears one, to keep the bronze dust out.'},
 eelbone:{slot:'mask',name:'Eelbone Jaw',text:'Swing 12% faster.',rate:1.12,lore:'Stiltmere children wore these to scare the lake.'},
 crown:{slot:'mask',name:'Candle Crown',text:'Skills recharge 20% faster.',cd:.8,lore:'The wax is always warm.'},
 visor:{slot:'mask',name:'Gravewarden Visor',text:'Take 15% less damage.',armor:.85,lore:'Horned, so the dead know whom to ask.'},
 ramskull:{slot:'mask',name:'Ram Skull',text:'Take 8% less damage. Dash recharges 15% faster.',armor:.92,dash:.85,lore:'The mountain rams never learned to go around things.'},
 sackhood:{slot:'mask',name:'Scarecrow Hood',text:'10% of hits deal double damage.',crit:.1,lore:'Crows leave you alone. So does everyone else.'},
 ringplate:{slot:'plate',name:"Ringer's Plate",hp:10,text:'+10 health.',lore:'Dented where the bell rope swung back.'},
 bogiron:{slot:'plate',name:'Bogiron Harness',hp:30,text:'+30 health.',lore:'Iron pulled from the mud, still smelling of it.'},
 waxhide:{slot:'plate',name:'Waxhide',hp:15,perk:'thorns',text:'+15 health. Anyone who hits you catches fire.',lore:'Dipped nine times, once for each candle.'},
 gravepl:{slot:'plate',name:'Headstone Plate',hp:20,armor:.88,text:'+20 health and 12% less damage taken.',lore:'The name on the stone has been scratched out.'},
 crimson:{slot:'mantle',name:'Crimson Mantle',text:'Move 6% faster.',speed:1.06,color:0x8f1420,lore:'The color of the Toll house, so the living can find you.'},
 tide:{slot:'mantle',name:'Tidecloak',text:'Dash recharges 40% faster.',dash:.6,color:0x1f6f70,lore:'Never quite dry.'},
 ember:{slot:'mantle',name:'Embertrail',text:'Your dash leaves fire behind it.',perk:'trail',color:0xb8501a,lore:'Its hem has been burning since the works closed.'},
 shroud:{slot:'mantle',name:'Pale Shroud',text:'Raising an ally adds 7 Grave instead of 10.',grave:7,color:0xb9b4a8,lore:'Cut for someone your size.'},
 frostcloak:{slot:'mantle',name:'Founder’s Coat',text:'+15 health. Move 3% faster.',hp:15,speed:1.03,color:0x3a5a86,lore:'Lined with goat hair, and still white with frost.'},
 eeltooth:{slot:'charm',name:'Eel Tooth',text:'12% of hits deal double damage.',crit:.12,shape:'tooth',lore:'Sharper than it was yesterday.'},
 coin:{slot:'charm',name:"Dead Man's Fare",text:'Once in each raid, survive a killing blow with 40 health.',perk:'revive',shape:'coin',lore:'Paid in advance.'},
 wickstub:{slot:'charm',name:'Wick Stub',text:'Fury fills 30% faster.',fury:1.3,shape:'candle',lore:'Burns at both ends if you let it.'},
 salt:{slot:'charm',name:'Salt Pouch',text:'Souls heal 3 more health.',soul:3,shape:'pouch',lore:'The marsh hates salt. The dead do not mind it.'}};
export const START={gear:{},gid:1,own:['glaive','tollmask','ringplate','crimson'],eq:{weapon:'glaive',mask:'tollmask',plate:'ringplate',mantle:'crimson',charm:null},lv:{},bronze:0,clear:{},hard:{},seen:{}};
// ---------- story ---------- lines are [speaker, words]
export const PROLOGUE=[
 ['bells','In the Sallow Fens, water covers everything sooner or later, even graves. So every village kept a bronze bell. It rang at dusk, and the drowned lay still to listen.'],
 ['crack','On the longest night of the year, someone broke all five great bells. The marsh went quiet. With nothing left to listen to, the dead got up.'],
 ['maren','The ringers of the Toll house died at their ropes. One apprentice was late to the tower that night. Maren Toll came home to a broken bell and one small handbell, still warm.'],
 ['blade','Maren melted the bronze and cast a blade. When it strikes, it rings, and for a moment the dead remember how to rest. That night the handbell spoke for the first time. It said: "Start with the lake."']];
export const STORY={
 stilt:{pre:[['Handbell','This is Stiltmere. I can hear all of them at once.'],['Maren','You can hear? You are a bell.'],['Handbell','And you are talking to one. Watch the gate.']],
  boss:[['Handbell','That one wove reeds for the whole village. Baskets, roofs, cradles.'],['Handbell','Now it only knows how to make walls.']],
  post:[['Maren','It is quiet now. Is this what the bells did?'],['Handbell','Every night, for everyone. You did it for one village.'],['Handbell','A boat crossed here on the longest night. It carried five hammers. Follow the causeway.']]},
 causeway:{pre:[['Handbell','Do not look at the water. It looks back.'],['Maren','Who would carry hammers to break a bell?'],['Handbell','Someone who was paid. Noll never asks what is in the box.']],
  boss:[['The Ferryman','One coin to cross. One coin to go back. Nobody ever needs the second.'],['Maren','You carried the hammers. Who paid you?'],['The Ferryman','Pay the fare, little ringer, and I will tell you on the way down.']],
  post:[['The Ferryman','It was a man with grave dirt on his hands. He wept the whole way over. I charged him double.'],['Maren','A gravedigger.'],['Handbell','There is a light at the oil works. She always kept a light on for him.'],['The Ferryman','And if you want to know who made the hammers, look up. The mountain is still working.']]},
 crag:{pre:[['Maren','Every great bell was cast up here.'],['Handbell','And the first thing I ever heard was a hammer. Listen. They have not stopped.']],
  boss:[['Hask','Five bells I made. The best work of my life, and I never once heard them crack.'],['Maren','You made the hammers too.'],['Hask','He asked if anything could break my bronze. I said nothing could. I had to know if I was right.']],
  post:[['Hask','One blow each. I counted them from up here. I was so proud of the hammers.'],['Maren','You could have said no.'],['Handbell','He is putting his tools down. I think that is his answer.']]},
 works:{pre:[['Maren','You said "she". You know who is in there.'],['Handbell','I know the smell of the wax. Please, be quick about it.']],
  boss:[['The Wickmother','Is that my girl? Come in from the dark. I kept every candle burning.'],['Maren','She thinks you are someone else.'],['Handbell','...'],['The Wickmother','You are so cold, my love. Come here and I will warm you.']],
  post:[['The Wickmother','Tell my husband the light went out. Tell him he can stop digging.'],['Maren','Odile Crail. The Sexton’s wife. They had a daughter.'],['Handbell','They did. She drowned in spring. Wren. She was nine.']]},
 reeds:{pre:[['Handbell','Two brothers gathered the tithe here. They took Crail’s last coin the week of the funeral.'],['Maren','Then he had nothing left to lose.'],['Handbell','He had one thing. He thought that if the bells stopped, she would wake up.']],
  boss:[['Elder Brother','A tenth of your grain.'],['Younger Brother','A tenth of your blood.'],['Elder Brother','Or simply all of it. We are not good with numbers.']],
  post:[['Maren','Did it work? When the bells broke, did Wren wake up?'],['Handbell','Yes. But she did not wake up in her own bones. She woke up in the nearest thing that could still ring.'],['Maren','...Wren?'],['Handbell','Take me to my father.']]},
 chapel:{pre:[['Handbell','He buried all of them himself, you know. Four hundred, after the fever. Nobody helped him.'],['Maren','And then he dug them all up again.'],['Handbell','He was looking for me.']],
  boss:[['Sexton Crail','Turn back, ringer. Not every grave is empty yet. She is in one of them. She has to be.'],['Maren','Crail. Stop digging and listen.'],['Sexton Crail','I broke the bells so I would never have to listen again!']],
  mid:[['Handbell','Papa. It is loud in there. Take the bell off.'],['Sexton Crail','That voice... No. No, you are a trick of the bronze!']],
  post:[['Sexton Crail','Wren? You sound just the same.'],['Handbell','You can put the spade down now, Papa. I am not in the ground.'],['Sexton Crail','Then ring for me. Just once. I am so tired.'],['','Maren rings the handbell. Across the Reedmarsh, for the first time since the longest night, the dead lie still.'],['Maren','One bell mended. Four to go.'],['Handbell','Maren... do you hear that? Far to the north, a bell is ringing. And nobody is left up there to ring it.']]}};
export const JOURNAL=[
 ['toll','The Toll house','seen:prologue','Ringers have kept the five great bells of the Sallow Fens for three hundred years. An apprentice learns the ropes, the bronze and the names of the dead, in that order. Maren had only reached the ropes.'],
 ['souls','Souls and the Grave','seen:prologue','A soul lingers for a few breaths after the body falls. Absorb it and you borrow its warmth. Raise it and it fights for you, but part of you goes into the ground to hold its place. Ringers call that debt the Grave.'],
 ['drowned','The Drowned','clear:stilt','Fishers, weavers and ferry passengers. They are not cruel. They are confused, and holding whatever they held last.'],
 ['thatch','Old Thatch','clear:stilt','The weaver of Stiltmere made the shields that every Reedback carries. The gate it guarded had no village left behind it.'],
 ['noll','Noll the Ferryman','clear:causeway','Noll drowned years before the bells cracked and never noticed. The coins on the hat are for passengers who could not pay. Noll meant to give them back.'],
 ['hask','Hask, the Quarrymaster','clear:crag','Hask cast three of the five great bells and forged the hammers that broke them, on a bet with himself. The founders under him froze at their benches on the longest night and kept working.'],
 ['tide','What the tide keeps','clear:causeway','Moormen drag the chains they were tied with. Tidecrawlers wear whatever the sea left them, and they jump when you stop watching.'],
 ['wicks','Wickthrowers','clear:works','Lamplighters from the works, still on their rounds. They throw burning oil at anything that is not lit.'],
 ['odile','Odile, the Wickmother','clear:works','Odile Crail lit a candle for each fever grave her husband dug. When their daughter drowned she lit the last one inside herself.'],
 ['tithe','The Tithe Brothers','clear:reeds','They collected for a lord who died before they were born. Nobody had told them to stop, and they never asked.'],
 ['straw','The Stookmen','clear:reeds','Farmers stuffed the empty clothes of the drowned to scare the crows. On the longest night the clothes remembered who used to wear them.'],
 ['crail','Sexton Crail','clear:chapel','He buried four hundred people alone, and the four hundred and first was his own child. He wore the broken chapel bell so that he would never hear another one.'],
 ['wren','Wren','clear:chapel','A soul with no body goes to the nearest thing that rings. On the longest night, that was an apprentice’s handbell. Wren has been awake inside it ever since.']];
