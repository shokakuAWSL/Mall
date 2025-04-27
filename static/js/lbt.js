let img = document.getElementById('map_img')
let images = document.getElementById('image')
let num1 = 29
let b = setInterval(function (){
        images.src="../static/img/img_"+num1+".jpg";
        num1++;
        if (num1>31){
            num1=29
        }
    },3500)
    img.onclick = function (){
        if (num1 === 29){
            img.href=""
        }
        if (num1 === 30){
            img.href=""
        }
        if (num1 === 31){
            img.href=""
        }

    }