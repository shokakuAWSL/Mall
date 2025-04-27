let sqxq = document.getElementById('sqxq')
let yhpl = document.getElementById('yhpl')
let pl = document.getElementById("pl")
let xq = document.getElementById("xq")
sqxq.onclick = function (){
    yhpl.style.borderLeft = 'none'
    sqxq.style.borderLeft = 'greenyellow 3px solid'
    xq.style.display = "flex"
    pl.style.display = "none"
}

yhpl.onclick = function (){
    sqxq.style.borderLeft = 'none'
    yhpl.style.borderLeft = 'greenyellow 3px solid'
    pl.style.display = "flex"
    xq.style.display = "none"
}