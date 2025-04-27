# 上下文管理
from .models import ncp_UserCarts
def login_status(request):
    if request.session.get('username'):
        name = request.session.get('username')
        num_gwc = len(ncp_UserCarts.objects.filter(username__contains=name))
        return {'name':name, 'num_gwc':num_gwc}
    else:
        return {'login':'登录','register':'注册'}