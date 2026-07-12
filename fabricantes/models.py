from django.db import models

# Create your models here.
class Fabricantes(models.Model):

    id_fabricante = models.AutoField(
        primary_key=True,
        verbose_name="Código do fabricante",
        null= False,
    )
    
    nome = models.CharField(
        max_length=100,
        verbose_name="Nome do fabricante",
        null = False,
    )
    cnpj = models.CharField(
        max_length=14,
        verbose_name="CNPJ do fabricante",
        null = False,
    )
    telefone = models.CharField(
        max_length=15,
        verbose_name="Telefone do fabricante",
        null = True,
    )
    cep = models.CharField(
        max_length=8,
        verbose_name="CEP do fabricante",
        null = True,
    )
    endereco = models.CharField(
        max_length=200,
        verbose_name="Endereço do fabricante",
        null = True,
    )
    numero = models.CharField(
        max_length=30,
        verbose_name='Número do endereço do fabricante',
        null = True,
        )
    complemento = models.CharField(
        max_length=30,
        verbose_name='Complemento do endereço do fabricante',
        null = True,
    )
    bairro = models.CharField(
        max_length=100,
        verbose_name="bairro do endereço do fabricante",   
        null=True, 
    )
    cidade = models.CharField(
        max_length=100,
        verbose_name='Cidade do endereço do fabricante',
    )
    estado = models.IntegerField(
        verbose_name='Estado do endereço do fabricante',
        null=False,
    )
    email = models.EmailField(
        max_length=100,
        verbose_name='Email do fabricante',
        null=True,
        blank=True,
    )
    class status(models.IntegerChoices):
        ATIVO = 0, 'Ativo'
        INATIVO = 1, 'Inativo'
    
    status = models.IntegerField(        
        verbose_name='Status do fabricante',
        null=False,
        choices=status.choices,
        default=0,
    )

    def __str__(self):
        return self.nome
