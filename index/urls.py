from django.urls import path,re_path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path(r'fwzx/', views.fwzx, name='fwzx'),
    path(r'^shouhuo/$', views.shouhuo, name='shouhuo'),
    path(r'fhfwzx/', views.fhfwzx, name='fhfwzx'),
    path(r'Sign_in/', views.Sign_in, name='Sign_in'),
    path('All_goods/',views.All_goods,name='All_goods'),
    path('All_goodszh/', views.All_goodszh, name='All_goodszh'),
    re_path('search/', views.search, name='search'),
    re_path('sp/(?P<names>.+)', views.sp, name='sp_cont'),
    re_path('gwc/', views.gwc, name='gwc'),
    re_path('gwc2/', views.gwc2, name='gwc2'),
    re_path('account/', views.account, name='account'),
    re_path('user/', views.user_updata, name='user'),
    re_path(r'DEL/(?P<name>.+)', views.DEL, name='DEL'),
    re_path('guanyu/', views.guanyu, name='guanyu'),
    re_path('fankui/', views.fankui, name='fankui'),
    re_path('user_out/', views.user_out, name='user_out'),
    re_path('finally/', views.final, name='finally'),

    #支付
    re_path(r"pay/", views.pay, name='pay')
]