import json
import os
import re
from itertools import chain
from alipay import AliPay
from django.http import JsonResponse
from django.shortcuts import render,HttpResponseRedirect,redirect
from .models import ncp_ShoppingUser,ncp_Message,ncp_UserCarts,ncp_Collect,Order_refund
# Create your views here.
from django.core.paginator import Paginator
import random
import tkinter.messagebox as ms
from python_web.Agricultural_products.Agricultural_products.urls import alipay_obj

from django.conf import settings


def home(request):
    if request.method == 'GET':
        return render(request, 'home.html')
    elif request.method == 'POST':
        if 'sj' in request.POST:
            cont = request.POST['sj']
            request.session["ncp_name"] = f"{cont}"
            request.session.set_expiry(0)
            return redirect(f'sp/{cont}')

        if 'but1' in request.POST:
            if request.session.get('username') == None:
                content = '请先登录'
                return render(request, 'login.html', locals())
            cont = request.POST.get('but1')
            sp_msg = ncp_Message.objects.filter(name__icontains=cont)
            if sp_msg.exists() == True:
                page_number = request.GET.get('page')
                paginator = Paginator(sp_msg, 9)
                page_objs = paginator.get_page(page_number)
                sousuo_cont = 1
                return render(request, 'sousuo.html', locals())
            elif sp_msg.exists() == False:
                lx_msj = ncp_Message.objects.filter(Commodity_category__icontains=cont)
                if lx_msj.exists() == True:
                    page_number = request.GET.get('page')
                    paginator = Paginator(lx_msj, 9)
                    page_objs = paginator.get_page(page_number)
                    sousuo_cont = 1
                    return render(request, 'sousuo.html', locals())
                else:
                    sousuo_cont = None
                    return render(request, 'sousuo.html', locals())
            else:
                sousuo_cont = None
                return render(request, 'sousuo.html', locals())

        if 'content' in request.POST:
            cont = request.POST.get('content')
            if cont != '':
                request.session['search'] = cont
                request.session.set_expiry(0)
                return HttpResponseRedirect('search')
        return render(request, 'home.html')



# 搜索
def search(request):
    if request.method == 'GET':
        if request.session.get('username') == None:
            content = '请先登录'
            return render(request,'login.html',locals())
        names = request.session.get('search')
        print(names)
        sp_msg = ncp_Message.objects.filter(name__icontains=names)
        if sp_msg.exists() == True:
            page_number = request.GET.get('page')
            paginator = Paginator(sp_msg, 9)
            page_objs = paginator.get_page(page_number)
            sousuo_cont = 1
            return render(request, 'sousuo.html', locals())
        elif sp_msg.exists() == False:
            lx_msj = ncp_Message.objects.filter(Commodity_category__icontains=names)
            if lx_msj.exists() == True:
                page_number = request.GET.get('page')
                paginator = Paginator(lx_msj, 9)
                page_objs = paginator.get_page(page_number)
                sousuo_cont = 1
                return render(request, 'sousuo.html', locals())
            else:
                sousuo_cont = None
                return render(request, 'sousuo.html', locals())
        else:
            sousuo_cont = None
            return render(request, 'sousuo.html', locals())
    elif request.method == 'POST':
        cont = request.POST.get('spnc')
        if cont != '':
            request.session["ncp_name"] = f"{cont}"
            request.session.set_expiry(0)
            request.session["shoucang"] = None
            request.session.set_expiry(0)
            return redirect(f'/sp/{cont}')
        return render(request, 'sousuo.html', locals())
def fenci(js):
    fc = ["[", "]", "'"]
    js = [i for i in js if i not in fc]
    test = []
    a = ''
    for i in js:
        if i != ',' and i != " ":
            a = a + i
            if a.count('g') == 2:
                test.append(f"{a}")
                a = ''
    return test

def ddh_generate(pp_name):
    cont = {'农业机械':"nyjx","植保机":'zbj',"果蔬蔬菜":"gssc","农机配件":"njpj",'百货':"bh",
            '种苗':'zm',"果蔬水果":"gssg",'百货茶':"bhc",
            '种苗畜牧鸡':'zmxmjm','种苗畜牧鸭':'zmxmym','种苗畜牧猪':'zmxmzm',}
    if pp_name in cont:
        num = [random.randint(0, 10) for _ in range(12)]
        a = cont[pp_name]
        for i in num:
            a = a+str(i)
        return a



#商品详情
def sp(request,names):
    if request.method == 'GET':
        if request.session.get('username') == None:
            content = '请先登录'
            return render(request,'login.html',{'content':content})

        if names != None:
            request.session["ncp_name"] = f"{names}"
            request.session.set_expiry(0)
            names = request.session["ncp_name"]
        names = re.sub(r"\s+", "", names)
        user = request.session.get('username')
        shou = request.session.get('shoucang')
        ncp_name = ncp_Message.objects.filter(name__contains=names)
        num = ncp_Collect.objects.filter(Collect_user__contains=user,Collect_name__contains=names)
        if num.exists():
            request.session["shoucang"] = 1
        else:
            request.session["shoucang"] = None
        shou = request.session.get('shoucang')
        js = ncp_name.values()
        videos =  js[0].get("video")
        Video = None
        if videos == 'None':
            Video = None
        else:
            Video = 1
        js = js[0].get("js_img")
        js = fenci(js)
        img1 = js[0]
        img2 = js[1]
        img3 = js[2]
        return render(request,'sp_cont.html',locals())

    elif request.method == 'POST':
        if 'sj' in request.POST:
            cont = request.POST['sj']
            request.session["ncp_name"] = f"{cont}"
            request.session.set_expiry(0)
            return redirect(f'sp/{cont}')
        if 'shoucang' in request.POST:
            sc = request.POST['shoucang']
            if sc == "收藏":
                names = request.session["ncp_name"]
                names = re.sub(r"\s+", "", names)
                ncp_name = ncp_Message.objects.filter(name__contains=names)
                if ncp_name.exists():
                    num = ncp_name[0].Favorites
                    sp_num = int(num)+1
                    ncp_Message.objects.filter(name=names).update(Favorites=sp_num)
                    nccp = ncp_Collect.objects.filter(Collect_name=names)
                    if nccp.exists():
                        pass
                    else:
                        ncp_Collect.objects.create(Collect_name=names,
                                                   Collect_user=request.session["username"],
                                                   price=ncp_name[0].Price,pps=ncp_name[0].Merchant_platform )
                    request.session["shoucang"] = 1
                    request.session.set_expiry(0)

                # ncp_Collect.objects.create(Collect_name=names,
                #                            Collect_user=request.session["username"],
                #                            price=ncp_name[0].Price, pps=ncp_name[0].Merchant_platform)
                request.session["shoucang"] = 1
                request.session.set_expiry(0)

            if sc == "取消收藏":
                names = request.session["ncp_name"]
                names = re.sub(r"\s+", "", names)
                ncp_name = ncp_Message.objects.filter(name=names)
                if ncp_name.exists():
                    num = ncp_name[0].Favorites
                    sp_num = int(num) - 1
                    ncp_Message.objects.filter(name=names).update(Favorites=sp_num)
                    request.session["shoucang"] = None
                    request.session.set_expiry(0)
                    ncp_Collect.objects.filter(Collect_name=names).delete()
        if "gwc" in request.POST:
            price = request.POST["gwc"]
            num = request.POST["sp_num"]
            names = request.session["ncp_name"]
            names = re.sub(r"\s+", "", names)
            ncp_name = ncp_Message.objects.filter(name__contains=names)
            ddh = ddh_generate(ncp_name[0].Commodity_category)
            sp_price = float(price) * int(num)
            ncp_UserCarts.objects.create(ddh=ddh,names=names,username=request.session["username"],
                                        spxq=ncp_name[0].details,
                                         Price=sp_price,sp_num=num,img=ncp_name[0].img)
        name = request.session["ncp_name"]

        return redirect(f'/sp/{name}')

def login(request):
    if request.method == 'GET':
        content = '请先登录'
        print(request.get_full_path())
        return render(request,'login.html',{'content':content})
    elif request.method == 'POST':
        name = request.POST['username']
        password = request.POST['password']
        yz = None
        if 'yzm' in request.POST:
            yz1 = request.POST['yzm']
            if yz1 == "5374":
                yz = True
            else:
                yz = False
        if 'yzm2' in request.POST:
            yz1 = request.POST['yzm2']
            if yz1 == "5964":
                yz = True
            else:
                yz = False
        if 'yzm3' in request.POST:
            yz1 = request.POST['yzm3']
            if yz1 == "HACK":
                yz = True
            else:
                yz = False

        if name and password != "":
            user = ncp_ShoppingUser.objects.filter(user__contains=name,password__contains=password)
            if user:
                if yz == True:
                    request.session["username"] = f"{name}"
                    request.session.set_expiry(0)

                    # return redirect(f'{request.get_full_path()}')
                    return render(request,'home.html')
                else:
                    content = '验证码错误,请重新输入'
                    return render(request,'login.html',{'content':content})
            else:
                if len(name)==11:
                    user = ncp_ShoppingUser.objects.filter(dh__contains=name,password__contains=password)
                    if user:
                        if yz == True:
                            username = user.first().user
                            print(username)
                            request.session["username"] = f"{username}"
                            request.session.set_expiry(0)
                            return redirect(f'{request.get_full_path()}')
                            # return render(request,'home.html')
                        else:
                            content = '验证码错误,请重新输入'
                            return render(request, 'login.html', {'content': content})
                    content = '账户或密码错误,请重新输入'
                    return render(request, 'login.html', {'content': content})
                else:
                    content = '请输入正确手机号'
                    return render(request, 'login.html', {'content': content})
        else:
            content = '请输入完整账户或密码'
            return render(request, 'login.html', {'content': content})
def Sign_in(request):
    if request.method == 'GET':
        return render(request,'Sign_in.html')
    elif request.method == 'POST':
        name = request.POST['username']
        password = request.POST['password']
        like = request.POST.getlist('likes')
        sex = request.POST.get('sex')
        dh = request.POST.get('dh')
        if name and password and like and sex != "" and dh != '':
            user = ncp_ShoppingUser.objects.filter(user__contains=name,dh__contains=dh)
            if user:
                content = '用户/电话已存在,请重新输入'
                return render(request,'Sign_in.html',{'content':content})
            content = '注册成功'
            ncp_ShoppingUser.objects.create(user=name,password=password,like=like,sex=sex,dh=dh)
            return render(request,'Sign_in.html',{'content':content})
        content = '请输入完整信息'
        return render(request, 'Sign_in.html', {'content': content})

def All_goods(request):
    if request.method == 'GET':
        if request.session.get('username') == None:
            content = '请先登录'
            return render(request,'login.html',{'content':content})
        name = request.session.get("username")
        tj_sp = ncp_ShoppingUser.objects.filter(user__contains=name).values()
        like = tj_sp[0].get('like').replace("'","").replace(" ","").replace("[","").replace("]","").split(",")
        arr3 = []
        for i in range(len(like)):
            cont = ncp_Message.objects.filter(Commodity_category__contains=like[i])
            arr3.extend(list(cont))
        page_number = request.GET.get('page')
        paginator = Paginator(arr3, 4)
        page_obj = paginator.get_page(page_number)
        return render(request, 'All_goods.html',locals())
    if request.method == 'POST':
        if 'sp' in request.POST:
            sp = request.POST.get('sp')
            request.session["ncp_name"] = f"{sp}"
            request.session.set_expiry(0)
            return redirect(f'/sp/{sp}')
        content = ncp_Message.objects.all()
        page_number = request.GET.get('page')
        paginators = Paginator(content, 9)
        page_objs = paginators.get_page(page_number)
        return render(request, 'All_goods.html', locals())

def All_goodszh(request):
    if request.method == 'GET':
        if request.session.get('username') == None:
            content = '请先登录'
            return render(request,'login.html',{'content':content})
        content = ncp_Message.objects.all()
        page_number = request.GET.get('page')
        paginators = Paginator(content, 9)
        page_objs = paginators.get_page(page_number)
        return render(request, 'All_goods_zh.html', locals())
    if request.method == 'POST':
        if 'sp' in request.POST:
            sp = request.POST.get('sp')
            if request.session.get('ncp_name') == None:
                request.session["ncp_name"] = f"{sp}"
                request.session.set_expiry(0)
                return redirect(f'/sp/{sp}')
            else:
                del request.session["ncp_name"]
                request.session["ncp_name"] = f"{sp}"
                print(request.session["ncp_name"])
                request.session.set_expiry(0)
                return redirect(f'/sp/{sp}')
        content = ncp_Message.objects.all()
        page_number = request.GET.get('page')
        paginators = Paginator(content, 9)
        page_objs = paginators.get_page(page_number)
        return render(request, 'All_goods_zh.html', locals())

def gwc(request):
    if request.method == 'GET':
        if request.session.get('username') == None:
            content = '请先登录'
            return render(request,'login.html',{'content':content})
        name = request.session.get("username")
        content = ncp_UserCarts.objects.filter(username__contains=name)
        if content.exists():
            conts = 1
            contents = ncp_UserCarts.objects.filter(username__contains=name).values('Price')
            num_gwc = sum([float(i['Price']) for i in contents])
            return render(request, 'gwc.html',locals())
        else:
            conts = None
            return render(request, 'gwc.html', locals())
    if request.method == 'POST':
        if "js" in request.POST:
            return redirect("/gwc2/")
def gwc2(request):
    if request.method == 'GET':
        return render(request, 'js_gwc.html')
    if request.method == 'POST':
        if "fh" in request.POST:
            return redirect("/gwc/")
        if 'tj' in request.POST:
            password = request.POST.get('password')
            if password != "":
                name = request.session.get("username")
                gwc = ncp_UserCarts.objects.filter(username__contains=name)
                gwc.delete()
                return redirect("/finally/")
        return redirect("/gwc2/")
def pay(request):
    app_private_key_string = open(os.path.join(settings.BASE_DIR, 'Alipay/ali_private_key.pem'), 'r').read()
    alipay_public_key_string = open(os.path.join(settings.BASE_DIR, 'Alipay/ali_public_key.pem'), 'r').read()
    alipay = AliPay(
        appid="2021000143605312",  # 这个是刚才你创建的时候保存的appid
        app_notify_url=None,  # 默认回调url
        app_private_key_string=app_private_key_string,
        # 支付宝的公钥，验证支付宝回传消息使用，不是你自己的公钥,
        alipay_public_key_string=alipay_public_key_string,
        sign_type="RSA2", # RSA 或者 RSA2
        debug = True  # 默认False
    )

    contents = ncp_UserCarts.objects.filter(username__contains=request.session.get("username")).values('Price')
    num_gwc = sum([float(i['Price']) for i in contents])
    num = [random.randint(0, 10) for _ in range(12)]
    a = 'final'
    for i in num:
        a = a + str(i)
    order_string = alipay.api_alipay_trade_page_pay(
            out_trade_no=f"20161112",  #交易单号
            total_amount=20, #共付金额
            subject='用户付款', #项目名称
            return_url="http://127.0.0.1:8000/finally", #支付成功后默认跳转的界面
            # notify_url="http://your_web/app/callback_post/"  # 这个用于接收回调的POST信息，具体返回值可在官方API列表查询
        )
    alipay_url ="https://openapi.alipaydev.com/gateway.do?" + order_string

    return redirect(alipay_url)

def user_updata(request):
    if request.method == 'GET':
        if request.session.get('username') == None:
            content = '请先登录'
            return render(request, 'login.html', {'content': content})
        return render(request, 'user.html')
    if 'tj' in request.POST:
        name = request.POST['username']
        password = request.POST['password']
        like = request.POST.getlist('likes')
        sex = request.POST.get('sex')
        dh = request.POST.get('dh')
        user = request.session.get('username')
        if name and password and dh != "":
            data = ncp_ShoppingUser.objects.filter(user=user)
            if data.exists:
                data.update(
                    user=name, password=password, sex=sex, like=like,dh=dh
                )
                cart = ncp_UserCarts.objects.filter(username=user)
                if cart.exists:
                    cart.update(username=name)
                    collect = ncp_Collect.objects.filter(Collect_user=user)
                    if collect.exists:
                        collect.update(Collect_user=name)
                        refund = Order_refund.objects.filter(user=user)
                        if refund.exists:
                            refund.update(user=name)
                            content = '修改完成'
                            request.session["username"] = f"{name}"
                            request.session.set_expiry(0)

                            return render(request, 'user.html', {'content':content})
        else:
            content = '请输入完整信息'
            return render(request, 'user.html',{'content':content})
def account(request):
    if request.method == 'GET':
        return render(request,'js_gwc.html')

# 购物车删除
def DEL(request,name):
    if request.method == 'GET':

        data = ncp_UserCarts.objects.filter(names__contains=name).first()
        if data:
            data.delete()
        return redirect('/gwc/')

# 服务中心
def fwzx(request):
    if request.method == 'GET':
        return render(request,'fwzx.html')
    elif request.method == 'POST':
        cont = request.POST['mk']
        if cont == '售后退款':
            return render(request,'shouhuo.html')
        if cont == '客服咨询':
            return render(request, 'kfzx.html')
    return render(request,'fwzx.html')

# 售后
def shouhuo(request):
    if request.method == 'GET':
        return render(request,'shouhuo.html')
    if request.method == 'POST':
        data = json.loads(request.body)
        ddh = data.get('ddh')
        tkly = data.get('tkly')
        if ddh!="" and tkly!="":
            tj = Order_refund.objects.filter(ddh=ddh)
            if tj.exists():
                data = {'content':"此商品已经申请退款"}
                return JsonResponse(data)
            else:
                data = {'content': "24小时内返还，请耐心等待"}
                Order_refund.objects.create(ddh=ddh, argument=tkly, user=request.session['username'])
                return JsonResponse(data)
        if ddh=="" and tkly=="":
            data = {'content': "请输入完整信息"}
            return JsonResponse(data)
def fhfwzx(request):
    return render(request,'fwzx.html')


# 关于我们
def guanyu(request):
    if request.method == 'GET':
        # return render(request,'guanyu.html')
        return redirect("/404/")

# url错误或者没有的页面统一跳转404
def fankui(request):
    if request.method == 'GET':
        return redirect('/404/')


# 退出用户登录
def user_out(request):
    if "username" in request.session:
        del request.session['username']
        return redirect('/')


def final(request):
    if request.method == 'GET':
        return render(request,'finally.html')




