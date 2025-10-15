from django.http import JsonResponse
from .tasks import add

def run_task(request):
    task = add.delay(4, 6)
    return JsonResponse({'task_id': task.id})