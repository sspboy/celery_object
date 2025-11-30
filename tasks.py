# -*- coding: utf-8 -*-
from celery import Celery
import logging, time, json, requests

app = Celery('tasks')              # 实例化app
app.config_from_object('celeryconfig')    # 通过实例加载配置


# 编辑标题
@app.task()
def Edit_product_title(P_id, Condition):
    print(P_id)
    print(Condition)
    return {"res": "修改标题方法调用"}


# 定时任务
def Load_time(pid):
    print('定时任务定义')
