from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.
class Usuarios(models.Model):
    class Sexo(models.IntegerChoices):
        MASCULINO = 1, "Masculino"
        FEMININO = 2, "Feminino"
        OUTRO = 3, "Outro"

    class Uf(models.IntegerChoices):
        BA = 1,'BA',
        ES = 2,'ES',
        MG = 3,'MG',
        PR = 4,'PR',
        RJ = 5,'RJ',
        RS = 6,'RS',
        SP = 7,'sp'         

    class Status(models.IntegerChoices):
        ATIVO = 1,'Ativo',
        INATIVO = 2,'Inativo'

    class Situacao_senha(models.IntegerChoices):
        SENHA_OK = 1,"Senha ok",
        TROCA_SENHA = 2,"Troca de Senha",   
    
    id_usuario = models.AutoField(
        primary_key=True,    
        verbose_name= 'Código',  
    )
    nome = models.CharField(
        max_length=100,
        null=False,
        verbose_name='Nome do usuário',
        )
    user_name = models.CharField(
        max_length=50,
        verbose_name='Nome de usuário',
        null = True,
    )
    sexo = models.IntegerField(
        choices=Sexo.choices,
        verbose_name='Sexo',
        null=False,
        blank=False,
    )
    situacao_senha = models.IntegerField(
        verbose_name='Situação da senha',
        null=False,
        blank=False,
        choices=Situacao_senha.choices,
        default=Situacao_senha.TROCA_SENHA
    )
    cpf = models.CharField(
        max_length=11,
        verbose_name='CPF',
        unique=True,
        validators=[RegexValidator(r'^\d{11}$', 'O CPF deve conter exatamente 11 dígitos numéricos.')]
    )
    telefone = models.CharField(
        max_length=14,
        verbose_name='Telefone',
        validators=[RegexValidator(regex=r'^\(\d{2}\)\d{4,5}-\d{4}$',message="Digite um telefone válido no formato (XX)XXXXX-XXXX ou (XX)XXXX-XXXX.")],
        # Como funciona essa regex:
        # ^\( → começa com parêntese de abertura
        # \d{2} → exatamente 2 dígitos (DDD)
        # \) → fecha o parêntese
        # \d{4,5} → número inicial (pode ter 4 ou 5 dígitos, para telefones fixos ou celulares)
        # - → hífen obrigatório
        # \d{4} → últimos 4 dígitos
        # $ → fim da string 
    )
    data_nascimento = models.DateField(
        verbose_name='Data de Nascimento',
        null=False,
        blank=False,
    )
    cep = models.CharField(
        max_length=8,
        verbose_name='CEP',
        null=True,
    )
    logradouro = models.CharField(
        max_length=200,
        verbose_name='logradouro',
        null= True,
    )
    numero = models.CharField(
        max_length=30,
        verbose_name='Número',
        null=True,
    )
    complemento = models.CharField(
        max_length=30,
        verbose_name='Complemento',
        null=False,
    )
    bairro = models.CharField(
        max_length=70,
        verbose_name='Bairro',
        null=True,
    )
    municipio = models.CharField(
        max_length=70,
        verbose_name='Município',
        null=True,
    )

    uf = models.IntegerField(
        verbose_name='UF',
        choices=Uf.choices,
        null=True,
        blank=False,
    )
    email=models.EmailField(
       verbose_name='E-mail', 
       unique=True,
       null=False,
       blank=False, 
    )
    status = models.IntegerField(
        verbose_name = 'Status',
        choices = Status.choices,
        default= 1,
    )

    senha = models.CharField(
        max_length=128,  # espaço suficiente para o hash
        verbose_name="Senha",
        null=False,
        blank=False,
        default=make_password("123456"),  # exemplo de senha padrão
    )

    # def set_senha(self, raw_password):
    #     """Criptografa e salva a senha"""
    #     self.senha = raw_password(raw_password)

    def set_senha(self, raw_password):
        self.senha = make_password(raw_password)


    def check_senha(self, raw_password):
        """Verifica se a senha informada confere"""
        return check_password(raw_password, self.senha)
    
    def __str__(self):
        return f"{self.nome} - {self.email} - {self.get_status_display()}"
