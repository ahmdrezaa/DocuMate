from django.shortcuts import render

def dashboard(request):
    return render(request, 'workspace/dashboard.html')
def input_repo(request):
    return render(request, 'workspace/input.html')
def export_repo(request):
    return render(request, 'workspace/export.html')