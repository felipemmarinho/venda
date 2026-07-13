from django.db import models
from fabricantes.models import Fabricantes

# Create your models here.
class Produtos(models.Model):
    id_produto = models.AutoField(
        primary_key=True,
        verbose_name='Código do produto',
    )
    nome_produto = models.CharField(
        max_length=100,
        null=False,
        verbose_name='Nome do produto'
    )
    preco_venda = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Proço de venda do produto',
        null=False,
    )
    preco_compra = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Preço de compra do produto',
        null=False,
    )

    class cor(models.IntegerChoices):
        Azul = 1,'Azul', 
        vermelho = 2 ,'vermelho', 
        verde = 3 , 'verde', 
        amarelo = 4 ,'amarelo', 
        branco  = 5 ,'branco',
        preto = 6 , 'preto', 
        marrom = 7,'marrom',

    cor_produto = models.IntegerField(
        choices=cor.choices,
        verbose_name='Cor do produtpo',
        null=False,
        blank=False,
    )
    dt_fabricacao = models.DateField(
       null=True,
       blank=True,
       verbose_name='Data de fabricação do produto',
    )
    descricao_produto = models.CharField(
        max_length=500,
        verbose_name='descrição do produto',
        null=True,
        blank=True,
    )
    imagem_produto = models.ImageField(   
        upload_to='produto/',  # cria subpasta dentro de media/
        null=True,
        blank=True,
        verbose_name="Imagem do Produto",
    )
    fabricante = models.ForeignKey(
        Fabricantes,
        verbose_name='fabricantes',
        on_delete=models.PROTECT,
        related_name='produto',
    )


    class Meta:
        db_table = 'produtoss'  # força o nome da tabela
    def __str__(self):
        return self.nome_produto