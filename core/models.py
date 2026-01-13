from django.db import models

class Projeto(models.Model):
    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('finalizado', 'Finalizado'),
    ]

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ativo'
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
