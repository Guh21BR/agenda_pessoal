from django.db import models

# Create your models here.
class Compromisso(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.CharField(max_length=300, blank=True)
    data = models.DateField()
    horario = models.TimeField()
    concluido = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.titulo} ({self.data} {self.horario})"