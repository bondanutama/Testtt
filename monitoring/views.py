from django.shortcuts import render
from .forms import PersonForm

def ViewBB(request):
    form = PersonForm()
    hasil = None

    if request.method == "POST":
        form = PersonForm(request.POST)
        if form.is_valid():
            person = form.save(commit=False)
            hasil = {
                'nama': person.nama,
                'imt': person.imt(),
                'klasifikasi': person.klasifikasi_imt(),
                'bbi': person.berat_badan_ideal()
            }

    return render(request, 'bbi.html', {
        'form': form,
        'hasil': hasil
    })
