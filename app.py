from flask import Flask
from tasks import *
app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World!'


@app.route('/edit')
def edit_title():
    # 创建任务hehe
    res = Edit_product_title.delay('123', '修改标题')
    print(res)
    return ''


if __name__ == '__main__':
    app.run(debug=True)


# 消费任务接口
# 消费抖音编辑商品任务
# 批量任务
# 定时任务