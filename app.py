from flask import Flask
from tasks import *
app = Flask(__name__)


@app.route('/')
def hello_world():
    return 'Hello World-批量服务启动:'


@app.route('/edit_title')
def edit_title():
    # 创建任务-修改标题
    res = Edit_product_title.delay('123', '修改标题')
    print(res)
    return ''


@app.route('/edit_price_stock')
def edit_price():
    # 创建任务-修改价格和库存、商家编码
    res = ''
    return ''


@app.route('/deit_cate_format')
def edit_cate_format():
    #创建任务-修改分类-商品属性
    res = ''
    return ''


if __name__ == '__main__':
    app.run(debug=True)


# 消费任务接口
# 消费抖音编辑商品任务
# 批量任务
# 定时任务