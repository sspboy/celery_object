# -*- coding: utf-8 -*-
from kombu import Exchange, Queue

# 组成: db+scheme://user:password@host:port/dbname 存储任务的redis地址
broker_url = 'redis://127.0.0.1:6379/2'         # 本地redis

# 使用数据库存储任务状态和结果。
result_backend = 'redis://127.0.0.1:6379/1'     # 本地结果存储

# broker_url = 'redis://r-bp1whnb31sscljg3rg:Shaoshipeng123@r-douxiaoer-redis.redis.rds.aliyuncs.com:6378/2'        # 云盘版redis
# result_backend = 'redis://r-bp1whnb31sscljg3rg:Shaoshipeng123@r-douxiaoer-redis.redis.rds.aliyuncs.com:6378/1'    # 云盘版

imports = ('tasks')   #导入的任务模块
timezone = 'Asia/Shanghai'      # 设置时区


enable_utc = True               # 日期：False为本地；True：为在线

# using serializer name
accept_content = ['json']
# or the actual content-type (MIME)
accept_content = ['application/json']
task_serializer = 'json'
result_serializer = 'json'

# 允许超时链接
broker_connection_retry_on_startup = True


#【任务设置】

# 路由
task_routes = {
    'tasks.Edit_product_title': {'queue': 'title'},     # 任务方法**tasks.Get_liuliu**：queue：**队列名称**
}

# 任务执行速率配置
task_annotations = {
    'tasks.Edit_product_title': {'rate_limit': '10/m'}
}






# 任务执行命令
# celery -A tasks worker --loglevel=INFO
# celery -A proj worker -l INFO

# 指定路由队列 来消费任务
# celery -A 【项目名称】 worker -Q 【队列名称】
# celery -A proj worker -Q title
# celery -A tasks worker -Q title --loglevel=info -P solo    ####（Windows 一定要带 -P solo）

