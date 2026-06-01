from django.contrib.auth.models import User
from django.db import models

from regras.models import Classe, Divindade, Item, Magia, Origem, Poder, Pericia, Raca


class Personagem(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="personagens")
    nome = models.CharField(max_length=100)
    raca = models.ForeignKey(Raca, on_delete=models.PROTECT, null=True, blank=True)
    origem = models.ForeignKey(Origem, on_delete=models.PROTECT, null=True, blank=True)
    divindade = models.ForeignKey(Divindade, on_delete=models.PROTECT, null=True, blank=True)
    # atributos base (sem modificadores de raça — aplicados no cálculo)
    forca = models.PositiveSmallIntegerField(default=10)
    destreza = models.PositiveSmallIntegerField(default=10)
    constituicao = models.PositiveSmallIntegerField(default=10)
    inteligencia = models.PositiveSmallIntegerField(default=10)
    sabedoria = models.PositiveSmallIntegerField(default=10)
    carisma = models.PositiveSmallIntegerField(default=10)
    # recursos mutáveis
    pv_atual = models.SmallIntegerField(default=0)
    pm_atual = models.SmallIntegerField(default=0)
    dinheiro = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    anotacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class NivelClasse(models.Model):
    """Suporta multiclasse: uma linha por classe adquirida."""
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="niveis")
    classe = models.ForeignKey(Classe, on_delete=models.PROTECT)
    nivel = models.PositiveSmallIntegerField(default=1)

    class Meta:
        unique_together = [("personagem", "classe")]

    def __str__(self):
        return f"{self.personagem} — {self.classe} {self.nivel}"


class PericiaPersonagem(models.Model):
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="pericias")
    pericia = models.ForeignKey(Pericia, on_delete=models.PROTECT)
    treinada = models.BooleanField(default=False)
    outros_bonus = models.SmallIntegerField(default=0)

    class Meta:
        unique_together = [("personagem", "pericia")]

    def __str__(self):
        return f"{self.personagem} — {self.pericia}"


class PoderPersonagem(models.Model):
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="poderes")
    poder = models.ForeignKey(Poder, on_delete=models.PROTECT)

    class Meta:
        unique_together = [("personagem", "poder")]


class MagiaConhecida(models.Model):
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="magias")
    magia = models.ForeignKey(Magia, on_delete=models.PROTECT)

    class Meta:
        unique_together = [("personagem", "magia")]


class ItemInventario(models.Model):
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="inventario")
    item = models.ForeignKey(Item, on_delete=models.PROTECT)
    quantidade = models.PositiveSmallIntegerField(default=1)
    equipado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.item} x{self.quantidade}"


class Mesa(models.Model):
    """Grupo de jogo: mestre + jogadores."""
    nome = models.CharField(max_length=100)
    mestre = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mesas_como_mestre")
    membros = models.ManyToManyField(User, blank=True, related_name="mesas_como_jogador")
    personagens = models.ManyToManyField(Personagem, blank=True, related_name="mesas")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        verbose_name_plural = "Mesas"

    def __str__(self):
        return self.nome
