var btu = document.getElementById('title_content')
var btu1 = document.getElementById('title_cont')
btu.addEventListener('click',function (){
     btu1.style.display = 'block';
})
btu1.onmouseleave = function (){
         btu1.style.display = 'none';
     }
if (btu){
let arr = ['土鸡蛋', '拖拉机', '水果种苗', '活畜', '中草药'];
let num = 0
let a = setInterval(function(){
    btu.placeholder = arr[num];
num++;
if (num>=arr.length){
    num=0
}
},4000)}
