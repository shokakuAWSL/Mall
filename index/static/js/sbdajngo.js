let tjs = document.getElementById('lx1')
let zhs = document.getElementById('lx2')
let usernames = document.getElementById('username')
let reigss = document.getElementById('user')
let ncp_nums = document.getElementById('num_text')
let sps = document.getElementById('ncp_num')

var chushi = ncp_nums.value;
var num = chushi;
var sp_num = sps;


reigss.onmouseleave = function (){
         reigss.style.display = 'none';
     }
usernames.onclick = function (){
    reigss.style.display='block';
}
tjs.onclick = function (){
    num++
    console.log(num)
    if(num > sp_num.innerText){
        num = sp_num.innerText;
    }
    ncp_nums.value = num;

}
zhs.addEventListener('click',function (){
    num = num-1;
    if(num <= chushi){
        num = chushi;
    }
    ncp_nums.value = num;
})




