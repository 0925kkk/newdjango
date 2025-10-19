from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def hello_view(request):
    """简单的 Hello World 视图"""
    return HttpResponse("<h1>Hello, World!</h1><p>欢迎来到我的 Django Hello 应用！</p>")

def hello_template_view(request):
    """使用模板的 Hello 视图"""
    context = {
        'title': 'Hello Django',
        'message': '这是一个使用模板的 Hello 页面',
        'features': ['简单易用', '功能强大', '社区活跃']
    }
    return render(request, 'hello/hello.html', context)
