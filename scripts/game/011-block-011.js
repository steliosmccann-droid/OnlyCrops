

// Original FarmVille crop values, classic 2009 era. Times are real milliseconds.
window.FarmCrops=(function(){
'use strict';
const SEEDS={
 artichoke:{name:'Αγκινάρα',icon:'🌱',cost:70,xp:2,reward:204,grow:92*3600000,level:6},
 pumpkin:{name:'Κολοκύθα',icon:'🎃',cost:30,xp:1,reward:68,grow:8*3600000,level:5},
 lilac:{name:'Πασχαλιά',icon:'🌸',cost:35,xp:1,reward:75,grow:10*3600000,level:4},
 squash:{name:'Κολοκυθάκι',icon:'🌱',cost:40,xp:2,reward:121,grow:46*3600000,level:4},
 peanut:{name:'Φιστίκι',icon:'🥜',cost:20,xp:1,reward:78,grow:16*3600000,level:1},
 strawberry:{name:'Φράουλα',icon:'🍓',cost:10,xp:1,reward:35,grow:4*3600000},
 soybean:{name:'Σόγια',icon:'🌱',cost:15,xp:2,reward:63,grow:24*3600000},
 eggplant:{name:'Μελιτζάνα',icon:'🍆',cost:25,xp:2,reward:88,grow:48*3600000},
 wheat:{name:'Σιτάρι',icon:'🌾',cost:35,xp:2,reward:115,grow:72*3600000},
 // Batch 11: historical Home Farm values, no limited-time or disputed entries.
 acorn_squash:{"name":"Acorn Squash","icon":"🌱","cost":175,"reward":258,"grow":36000000,"xp":1,"level":36},
 aloe_vera:{"name":"Aloe Vera","icon":"🌱","cost":50,"reward":85,"grow":21600000,"xp":1,"level":14},
 asparagus:{"name":"Asparagus","icon":"🌱","cost":220,"reward":357,"grow":57600000,"xp":2,"level":37},
 basil:{"name":"Basil","icon":"🌱","cost":300,"reward":400,"grow":36000000,"xp":1,"level":48},
 bell_pepper:{"name":"Bell Pepper","icon":"🌱","cost":75,"reward":198,"grow":165600000,"xp":2,"level":11},
 blackberry:{"name":"Blackberry","icon":"🌱","cost":75,"reward":117,"grow":14400000,"xp":1,"level":29},
 blueberry:{"name":"Blueberry","icon":"🌱","cost":50,"reward":91,"grow":14400000,"xp":1,"level":17},
 broccoli:{"name":"Broccoli","icon":"🌱","cost":200,"reward":473,"grow":165600000,"xp":2,"level":35},
 cabbage:{"name":"Cabbage","icon":"🌱","cost":140,"reward":388,"grow":165600000,"xp":2,"level":27},
 carrot:{"name":"Carrot","icon":"🌱","cost":110,"reward":200,"grow":43200000,"xp":1,"level":22},
 coffee:{"name":"Coffee","icon":"🌱","cost":120,"reward":243,"grow":57600000,"xp":1,"level":23},
 cotton:{"name":"Cotton","icon":"🌱","cost":75,"reward":207,"grow":248400000,"xp":2,"level":9},
 cranberry:{"name":"Cranberry","icon":"🌱","cost":55,"reward":98,"grow":36000000,"xp":1,"level":10},
 cucumber:{"name":"Cucumber","icon":"🌱","cost":290,"reward":450,"grow":82800000,"xp":2,"level":43},
 grape:{"name":"Grape","icon":"🌱","cost":85,"reward":270,"grow":82800000,"xp":2,"level":19},
 lavender:{"name":"Lavender","icon":"🌱","cost":160,"reward":384,"grow":165600000,"xp":2,"level":30},
 onion:{"name":"Onion","icon":"🌱","cost":170,"reward":275,"grow":43200000,"xp":1,"level":34},
 pineapple:{"name":"Pineapple","icon":"🌱","cost":95,"reward":242,"grow":165600000,"xp":2,"level":15},
 potato:{"name":"Potato","icon":"🌱","cost":135,"reward":345,"grow":248400000,"xp":2,"level":21},
 raspberry:{"name":"Raspberry","icon":"🌱","cost":20,"reward":46,"grow":7200000,"xp":0,"level":8},
 rice:{"name":"Rice","icon":"🌱","cost":45,"reward":96,"grow":43200000,"xp":1,"level":7},
 sunflower:{"name":"Sunflower","icon":"🌱","cost":135,"reward":315,"grow":82800000,"xp":2,"level":25},
 tomato:{"name":"Tomato","icon":"🌱","cost":100,"reward":173,"grow":28800000,"xp":1,"level":20},
 watermelon:{"name":"Watermelon","icon":"🌱","cost":130,"reward":348,"grow":331200000,"xp":2,"level":18},
 yellow_melon:{"name":"Yellow Melon","icon":"🌱","cost":205,"reward":528,"grow":331200000,"xp":2,"level":33}
};
function stage(crop,now=Date.now()){
 if(!crop||!SEEDS[crop.seed]||!Number.isFinite(crop.plantedAt))return 'invalid';
 const t=Math.max(0,now-crop.plantedAt),grow=SEEDS[crop.seed].grow;
 if(t<grow)return 'growing';
 const witherAt=Number.isFinite(crop.witherAt)?crop.witherAt:crop.plantedAt+grow*2.5;
 if(now<witherAt)return 'ripe';
 return 'withered';
}
function plant(plot,seed,wallet,now=Date.now()){
 const d=SEEDS[seed];
 if(!plot||plot.kind!=='plot'||plot.soil!=='ready'||plot.crop)return {ok:false,reason:'Χρειάζεται άδειο οργωμένο χωράφι'};
 if(!d)return {ok:false,reason:'Άγνωστος σπόρος'};
 if(!Number.isFinite(wallet.coins)||wallet.coins<d.cost)return {ok:false,reason:'Δεν έχεις αρκετά Coins'};
 if(!Number.isFinite(now)||now<0)return {ok:false,reason:'Μη έγκυρος χρόνος'};
 wallet.coins-=d.cost;wallet.xp+=d.xp;plot.crop={seed,plantedAt:now,witherAt:now+d.grow*(2+Math.random()*0.5)};return {ok:true,cost:d.cost,xp:d.xp};
}
function fertilize(plot,now=Date.now()){
 if(!plot||plot.kind!=='plot'||plot.soil!=='ready'||plot.fertilized||(plot.crop&&['withered','invalid'].includes(stage(plot.crop,now))))return {ok:false};
 plot.fertilized=true;return {ok:true};
}
function harvest(plot,wallet,now=Date.now()){
 if(!plot||plot.kind!=='plot'||!plot.crop)return {ok:false,reason:'Δεν υπάρχουν φυτά'};
 const status=stage(plot.crop,now);
 if(status==='growing')return {ok:false,reason:'Τα φυτά δεν έχουν ωριμάσει'};
 if(status==='withered')return {ok:false,reason:'Τα φυτά μαράθηκαν· χρειάζονται ξανά όργωμα'};
 if(status!=='ripe')return {ok:false,reason:'Μη έγκυρη καλλιέργεια'};
 const reward=SEEDS[plot.crop.seed].reward;wallet.coins+=reward;const xp=plot.fertilized===true?1:0;wallet.xp+=xp;delete plot.fertilized;plot.crop=null;plot.soil='fallow';return {ok:true,reward,xp};
}
function wither(plot,now=Date.now()){
 if(plot&&plot.kind==='plot'&&plot.crop&&stage(plot.crop,now)==='withered'){
  delete plot.fertilized;plot.crop=null;plot.soil='fallow';return true;
 }return false;
}
return {SEEDS,stage,plant,harvest,wither,fertilize};
})();

