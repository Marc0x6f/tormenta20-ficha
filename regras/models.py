from django.db import models


class Pericia(models.Model):
    ATRIBUTOS = [
        ("FOR", "Força"),
        ("DES", "Destreza"),
        ("CON", "Constituição"),
        ("INT", "Inteligência"),
        ("SAB", "Sabedoria"),
        ("CAR", "Carisma"),
    ]
    nome = models.CharField(max_length=60, unique=True)
    atributo_base = models.CharField(max_length=3, choices=ATRIBUTOS)
    penalidade_armadura = models.BooleanField(default=False)
    so_treinada = models.BooleanField(default=False)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Perícia"
        verbose_name_plural = "Perícias"

    def __str__(self):
        return self.nome


class Poder(models.Model):
    TIPOS = [
        ("GERAL", "Geral"),
        ("COMBATE", "Combate"),
        ("MAGIA", "Magia"),
        ("DESTINO", "Destino"),
        ("RACIAL", "Racial"),
        ("DIVINO", "Divino"),
        ("CLASSE", "Classe"),
    ]
    nome = models.CharField(max_length=100, unique=True)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    descricao = models.TextField()
    prerequisito = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Raca(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    tamanho = models.CharField(max_length=20, default="Médio")
    deslocamento = models.PositiveSmallIntegerField(default=9)
    mod_forca = models.SmallIntegerField(default=0)
    mod_destreza = models.SmallIntegerField(default=0)
    mod_constituicao = models.SmallIntegerField(default=0)
    mod_inteligencia = models.SmallIntegerField(default=0)
    mod_sabedoria = models.SmallIntegerField(default=0)
    mod_carisma = models.SmallIntegerField(default=0)
    poderes_raciais = models.ManyToManyField(Poder, blank=True, related_name="racas")
    descricao = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Raça"
        verbose_name_plural = "Raças"

    def __str__(self):
        return self.nome


class Classe(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    pv_inicial = models.PositiveSmallIntegerField()
    pv_por_nivel = models.PositiveSmallIntegerField()
    pm_por_nivel = models.PositiveSmallIntegerField()
    qtd_pericias_treinadas = models.PositiveSmallIntegerField()
    pericias_disponiveis = models.ManyToManyField(Pericia, blank=True)
    descricao = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Divindade(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    portfolio = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Origem(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    poderes = models.ManyToManyField(Poder, blank=True, related_name="origens")
    pericias_disponiveis = models.ManyToManyField(Pericia, blank=True, related_name="origens")
    descricao = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]
        verbose_name_plural = "Origens"

    def __str__(self):
        return self.nome


class Magia(models.Model):
    ESCOLAS = [
        ("ABJ", "Abjuração"),
        ("ADV", "Adivinhação"),
        ("ENC", "Encantamento"),
        ("EVO", "Evocação"),
        ("ILU", "Ilusão"),
        ("INV", "Invocação"),
        ("NEC", "Necromancia"),
        ("TRA", "Transmutação"),
    ]
    nome = models.CharField(max_length=100, unique=True)
    circulo = models.PositiveSmallIntegerField()
    escola = models.CharField(max_length=3, choices=ESCOLAS, blank=True)
    execucao = models.CharField(max_length=60)
    alcance = models.CharField(max_length=60)
    duracao = models.CharField(max_length=60)
    resistencia = models.CharField(max_length=60, blank=True)
    descricao = models.TextField()
    classes = models.ManyToManyField(Classe, blank=True, related_name="magias")

    class Meta:
        ordering = ["circulo", "nome"]

    def __str__(self):
        return f"{self.nome} (círculo {self.circulo})"


class Item(models.Model):
    CATEGORIAS = [
        ("ARMA", "Arma"),
        ("ARMADURA", "Armadura"),
        ("ESCUDO", "Escudo"),
        ("GERAL", "Geral"),
    ]
    nome = models.CharField(max_length=100, unique=True)
    categoria = models.CharField(max_length=10, choices=CATEGORIAS)
    preco = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    peso = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    descricao = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome
