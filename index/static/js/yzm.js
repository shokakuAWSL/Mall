let yz_num = 1;
let yz_b = document.getElementById('but-yz');
let yz_a = document.getElementById('yz');
yz_a.addEventListener('click',function (){
    yz_num = yz_num+1;
    yz_b.name='yzm'+yz_num;
    yz_a.src="../static/img/yz_"+yz_num+".jpg";
    if (yz_num>2){
        yz_num=0;
    }
})
