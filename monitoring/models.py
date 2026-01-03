from django.db import models

class Person(models.Model):
    GENDER_CHOICES = (
        ('L', 'Pria'),
        ('P', 'Wanita'),
    )

    nama = models.CharField(max_length=100, null= True, blank= True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null= True, blank= True)
    BB = models.IntegerField(help_text="Berat Badan (kg)", null= True, blank= True)
    TB = models.FloatField(help_text="Tinggi Badan (cm)", null= True, blank= True)

    # Hitung IMT
    def imt(self):
        tb_meter = self.TB / 100
        return self.BB / (tb_meter * tb_meter)

    # Klasifikasi IMT
    def klasifikasi_imt(self):
        imt = self.imt()
        if imt < 18.5:
            return "Kurus"
        elif imt <= 24.9:
            return "Normal"
        else:
            return "Obesitas"

    # Berat Badan Ideal berdasarkan gender
    def berat_badan_ideal(self):
        if self.gender == 'P':  # Wanita
            return self.TB - 105
        else:  # Pria
            return self.TB - 100

    def __str__(self):
        return self.nama
