from django.shortcuts import render
from .forms import StudentForm
from .models import Student

def main(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'success.html')
    else:
        form = StudentForm()
    return render(request, 'form.html', {'form':form})
def view_records(request):
    records = Student.objects.all()
    return render(request, 'records.html', {'records':records})
