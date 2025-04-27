from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import render,HttpResponse,redirect
# from first_practice.firstapp.models import User_login

class my1(MiddlewareMixin):
    def process_response(self,request,response):
        if response.status_code == 404:
            return HttpResponse("<h1>404</h1><br><h2>暂无此页面，以后再来看看吧</h2>")
        return response
    def process_exception(self,request,exception):
        print(exception)