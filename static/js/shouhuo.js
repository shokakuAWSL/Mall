let ajax_btu = document.getElementById('ajax_btu')

ajax_btu.onclick = $(function (){
        $.ajax({
            url:"{% url 'shouhuo' %}",
            type:'post',
            // 接收数据格式
            dataType:"json",
            // 传去的参数
            // data:
            // 后端传的参数
            success:function (res){
                window.alert(res)
            }
        })
})