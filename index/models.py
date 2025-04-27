from django.db import models

# Create your models here.


class ncp_ShoppingUser(models.Model):
    user = models.CharField(max_length=25,verbose_name='用户名',unique=True)
    password = models.CharField(max_length=30,verbose_name='密码')
    sex = models.CharField(max_length=20, verbose_name='性别')
    dh = models.CharField(max_length=30, verbose_name='电话号码',null=True)
    like = models.CharField(max_length=300,verbose_name='偏好')
    Favorites = models.CharField(max_length=500, verbose_name='收藏')
    def __str__(self):
        return f'{self.user},{self.password},{self.sex},{self.like},{self.Favorites}'

    class Meta:
        db_table = 'ncp_ShoppingUser'
        verbose_name_plural = '注册信息'

class ncp_UserCarts(models.Model):
    ddh = models.CharField(max_length=200,verbose_name='订单号',unique=True)
    names = models.CharField(max_length=200,verbose_name='商品名称')
    spxq = models.CharField(max_length=100,verbose_name='商品详情')
    Price = models.CharField(max_length=20,verbose_name='商品价格')
    sp_num = models.CharField(max_length=100,verbose_name='商品数目',null=True)
    img = models.CharField(max_length=50,verbose_name='图片')
    username = models.CharField(max_length=25,verbose_name='用户名称')
    ddzt = models.CharField(max_length=100,verbose_name='订单状态',null=True)
    def __str__(self):
        return f'{self.names},{self.spxq},{self.Price},{self.username},{self.img},{self.ddzt}'
    class Meta:
        db_table = 'ncp_UserCarts'
        verbose_name_plural = '用户购买记录'
class ncp_Message(models.Model):
    name = models.CharField(max_length=25,verbose_name='商品名称',unique=True)
    Merchant_platform = models.CharField(max_length=25,verbose_name='商家平台')
    Commodity_category = models.CharField(max_length=100,verbose_name='商品类别')
    Favorites = models.IntegerField(default=66,verbose_name='收藏量')
    commentcount  = models.IntegerField(default=66,verbose_name='评论量')
    Price = models.CharField(max_length=20,verbose_name='商品价格')
    spjs = models.CharField(max_length=500,verbose_name='商品介绍',null=True)
    dw = models.CharField(max_length=200,verbose_name='单位',null=True)
    stock = models.CharField(max_length=20,verbose_name='存货')
    details = models.CharField(max_length=500, verbose_name='商品详情')
    img = models.CharField(max_length=20,verbose_name='图片名称')
    didian = models.CharField(max_length=200,verbose_name='发货地点',null=True)
    qipi = models.CharField(max_length=100,verbose_name='起批量',null=True)
    chushi = models.CharField(max_length=100,verbose_name='初始起批量',null=True,default=1)
    js_img = models.CharField(max_length=100,verbose_name='商品介绍图片名称',null=True)
    video = models.CharField(max_length=20,verbose_name='视频名称',null=True)
    def __str__(self):
        return (f'{self.name},{self.Merchant_platform},{self.Commodity_category},{self.Favorites},{self.commentcount}'
                f'{self.Price},{self.stock},{self.img}')

    class Meta:
        db_table = 'ncp_Message'
        verbose_name_plural = '商品信息'

class ncp_Collect(models.Model):
    Collect_name = models.CharField(max_length=200,verbose_name='收藏的商品名',unique=True)
    Collect_user = models.CharField(max_length=200,verbose_name='收藏的用户名')
    pps = models.CharField(max_length=200,verbose_name='品牌商')
    price = models.CharField(max_length=200,verbose_name='商品价格')

    def __str__(self):
        return (f'{self.Collect_name},{self.Collect_user},{self.pps},{self.price}')

    class Meta:
        db_table = 'ncp_Collect'
        verbose_name_plural = '商品收藏信息'

class Order_refund(models.Model):
    ddh = models.CharField(max_length=200,verbose_name='订单号',unique=True)
    argument = models.CharField(max_length=500,verbose_name='退款理由',null=True)
    user = models.CharField(max_length=200,verbose_name='用户',null=True)

    def __str__(self):
        return (f'{self.ddh},{self.argument},{self.user}')

    class Meta:
        db_table = 'Order_refund'
        verbose_name_plural = '退款详情'