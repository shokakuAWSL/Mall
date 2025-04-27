let  sc_img = document.getElementById('sc')


var sc_num = 1

sc_img.addEventListener('click',function (){
    if (sc_num===1){
        document.getElementById('sc_img').setAttribute('href','#icon-star__easyico');
        sc_num = 0
    }
    else {
        document.getElementById('sc_img').setAttribute('href','#icon-shoucang');
        sc_num = 1
    }
})

