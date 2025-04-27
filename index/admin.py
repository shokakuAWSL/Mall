from django.contrib import admin
from .models import ncp_ShoppingUser,ncp_UserCarts,ncp_Message,ncp_Collect,Order_refund
from django.http import HttpResponse
from django.utils.encoding import escape_uri_path
from openpyxl import Workbook
# Register your models here.


class StuInfoAdmin(admin.ModelAdmin):

    # 每页显示5条记录
    list_per_page = 5
    # 设置显示的字段
    list_display = ('id','user','password','sex','like','Favorites','dh')
#     设置可编辑字段
    fields = ('user','password','sex','like','Favorites','dh')
#     设置以连接展示的字段
    list_display_links = ('user','password','sex','dh')
#     设置可搜索
    search_fields = ('user','sex','dh')
#     设置过滤字段
    list_filter = ('sex',)
    def download_exel(self, request, queryset):
        file_name = "用户信息.xlsx"
        meta = self.model._meta
        # 模型所有字段
        file_names = [file.name for file in meta.fields]
        #  定义响应的内容
        response = HttpResponse(content_type='application/msexcel')
    #        定义响应的数据格式
        response['Content-Disposition'] =\
            f'attachment;filename={escape_uri_path(file_name)}'
#         创建文本
        wb = Workbook()
        ws = wb.active
        ws.append(['序号','用户名','密码','性别','偏好','收藏','电话'])
        for obj in queryset:
            for field in file_names:
                #将模型属性值组成列表
                data = [getattr(obj,field) for field in file_names]
            #写入模型属性值
            ws.append(data)
        #存入
        wb.save(response)
        return response
    #添加到下拉菜单
    download_exel.short_description = '下载用户信息'
    #添加到action中
    actions = (download_exel,)

class gwc_info(admin.ModelAdmin):

        # 每页显示5条记录
        list_per_page = 5
        # 设置显示的字段
        list_display = ('id', "ddh",'names', 'Price', 'spxq', 'username','sp_num','ddzt')
        #     设置可编辑字段
        fields = ('names',"ddh", 'spxq', 'Price', 'username','sp_num','ddzt')
        #     设置以连接展示的字段
        list_display_links = ('names', 'Price', 'username','ddzt')
        #     设置可搜索
        search_fields = ('names','Price', 'username','sp_num','ddzt')
        #     设置过滤字段
        list_filter = ('username',"ddh",'ddzt')

        def download_exel(self, request, queryset):
            file_name = "购物信息.xlsx"
            meta = self.model._meta
            # 模型所有字段
            file_names = [file.name for file in meta.fields]
            #  定义响应的内容
            response = HttpResponse(content_type='application/msexcel')
            #        定义响应的数据格式
            response['Content-Disposition'] = \
                f'attachment;filename={escape_uri_path(file_name)}'
            #         创建文本
            wb = Workbook()
            ws = wb.active
            ws.append(['序号', '订单号','商品名称', '商品详情', '商品价格', '用户名称','订单状态'])
            for obj in queryset:
                for field in file_names:
                    # 将模型属性值组成列表
                    data = [getattr(obj, field) for field in file_names]
                # 写入模型属性值
                ws.append(data)
            # 存入
            wb.save(response)
            return response

        # 添加到下拉菜单
        download_exel.short_description = '下载购物信息'
        # 添加到action中
        actions = (download_exel,)


class Sp_msg(admin.ModelAdmin):
    # 每页显示5条记录
    list_per_page = 5
    # 设置显示的字段
    list_display = ('id', 'name', 'Merchant_platform', 'Commodity_category',
                    'Favorites', 'commentcount', 'Price',
                    'spjs','dw','stock','details', 'img','qipi','chushi',
                    'didian','js_img','video')
    #     设置可编辑字段
    fields = ( 'name', 'Merchant_platform', 'Commodity_category',
                    'Favorites', 'commentcount', 'Price',
                    'spjs','dw','stock','details', 'img','qipi','chushi',
                    'didian','js_img','video')
    #     设置以连接展示的字段
    list_display_links = ('name', 'Price', 'img','details','js_img','video')
    #     设置可搜索
    search_fields = ('Merchant_platform', 'Merchant_platform','name','didian')
    #     设置过滤字段
    list_filter = ('Commodity_category','Merchant_platform','didian','name')

    def download_exel(self, request, queryset):
        file_name = "商品信息.xlsx"
        meta = self.model._meta
        # 模型所有字段
        file_names = [file.name for file in meta.fields]
        #  定义响应的内容
        response = HttpResponse(content_type='application/msexcel')
        #        定义响应的数据格式
        response['Content-Disposition'] = \
            f'attachment;filename={escape_uri_path(file_name)}'
        #         创建文本
        wb = Workbook()
        ws = wb.active
        ws.append(['序号', '商品名称', '商家平台', '商品类别', '收藏量',
                   '评论量', '商品价格', '商品介绍','单位',
                   '存货','商品详情','图片名称','起批量','初始起批量','发货地点',
                   '商品介绍图片名称','视频名称'])
        for obj in queryset:
            for field in file_names:
                # 将模型属性值组成列表
                data = [getattr(obj, field) for field in file_names]
            # 写入模型属性值
            ws.append(data)
        # 存入
        wb.save(response)
        return response

    # 添加到下拉菜单
    download_exel.short_description = '下载商品信息'
    # 添加到action中
    actions = (download_exel,)

class Sp_collect(admin.ModelAdmin):
    # 每页显示5条记录
    list_per_page = 5
    # 设置显示的字段
    list_display = ('Collect_name','Collect_user','pps','price')
    #     设置可编辑字段
    fields = ( 'Collect_name', 'Collect_user', 'pps',
                    'price')
    #     设置以连接展示的字段
    list_display_links = ('Collect_name', 'Collect_user', 'pps','price')
    #     设置可搜索
    search_fields = ('Collect_name', 'Collect_user','pps')
    #     设置过滤字段
    list_filter = ('Collect_name','Collect_user','pps')

    def download_exel(self, request, queryset):
        file_name = "商品信息.xlsx"
        meta = self.model._meta
        # 模型所有字段
        file_names = [file.name for file in meta.fields]
        #  定义响应的内容
        response = HttpResponse(content_type='application/msexcel')
        #        定义响应的数据格式
        response['Content-Disposition'] = \
            f'attachment;filename={escape_uri_path(file_name)}'
        #         创建文本
        wb = Workbook()
        ws = wb.active
        ws.append(['序号', '收藏的商品名', '收藏的用户名', '品牌商', '商品价格'])
        for obj in queryset:
            for field in file_names:
                # 将模型属性值组成列表
                data = [getattr(obj, field) for field in file_names]
            # 写入模型属性值
            ws.append(data)
        # 存入
        wb.save(response)
        return response

    # 添加到下拉菜单
    download_exel.short_description = '下载用户收藏信息'
    # 添加到action中
    actions = (download_exel,)

class Sp_tuikan(admin.ModelAdmin):
    # 每页显示5条记录
    list_per_page = 5
    # 设置显示的字段
    list_display = ('ddh','argument','user')
    #     设置以连接展示的字段
    list_display_links = ('ddh','argument','user')
    #     设置可搜索
    search_fields = ('ddh', 'user')
    #     设置过滤字段
    list_filter = ('ddh','user')

    def download_exel(self, request, queryset):
        file_name = "退款详情.xlsx"
        meta = self.model._meta
        # 模型所有字段
        file_names = [file.name for file in meta.fields]
        #  定义响应的内容
        response = HttpResponse(content_type='application/msexcel')
        #        定义响应的数据格式
        response['Content-Disposition'] = \
            f'attachment;filename={escape_uri_path(file_name)}'
        #         创建文本
        wb = Workbook()
        ws = wb.active
        ws.append(['序号', '订单号', '退款理由', '用户'])
        for obj in queryset:
            for field in file_names:
                # 将模型属性值组成列表
                data = [getattr(obj, field) for field in file_names]
            # 写入模型属性值
            ws.append(data)
        # 存入
        wb.save(response)
        return response

    # 添加到下拉菜单
    download_exel.short_description = '下载用户退款详情'
    # 添加到action中
    actions = (download_exel,)

# 注册
admin.site.register(ncp_ShoppingUser, StuInfoAdmin)
admin.site.register(ncp_UserCarts, gwc_info)
admin.site.register(ncp_Message, Sp_msg)
admin.site.register(ncp_Collect, Sp_collect)
admin.site.register(Order_refund, Sp_tuikan)