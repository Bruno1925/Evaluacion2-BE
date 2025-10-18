from django.db import models


    
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nombre    
    
class Guitarra(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.CharField(max_length=20)
    stock = models.IntegerField(null=True)
    descripcion = models.CharField(max_length=100)
    imagen = models.CharField(max_length=255)
    categoria = models.ForeignKey(
        Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name='guitarras'
    )    

    def __str__(self):
        return self.nombre    