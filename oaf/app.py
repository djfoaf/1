from flask import Flask, render_template
import os

app = Flask(__name__)

# 配置静态文件夹
app.static_folder = 'static'

# 主页面路由
@app.route('/')
def index():
    return render_template('index.html')

# Python基础页面路由
@app.route('/python_basic')
def python_basic():
    return render_template('python_basic.html')

# 数据采集与处理页面路由
@app.route('/data_collection')
def data_collection():
    return render_template('data_collection.html')

# 数据分析技术页面路由
@app.route('/data_analysis')
def data_analysis():
    return render_template('data_analysis.html')

# 数据库技术与应用页面路由
@app.route('/database_tech')
def database_tech():
    return render_template('database_tech.html')

# 企业财务数据分析页面路由
@app.route('/financial_analysis')
def financial_analysis():
    return render_template('financial_analysis.html')

# 应用统计实务页面路由
@app.route('/applied_statistics')
def applied_statistics():
    return render_template('applied_statistics.html')

if __name__ == '__main__':
    app.run(debug=True)
