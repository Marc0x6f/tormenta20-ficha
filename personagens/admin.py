from django.contrib import admin

from .models import (
    ItemInventario,
    MagiaConhecida,
    Mesa,
    NivelClasse,
    PericiaPersonagem,
    Personagem,
    PoderPersonagem,
)


class NivelClasseInline(admin.TabularInline):
    model = NivelClasse
    extra = 1


class PericiaPersonagemInline(admin.TabularInline):
    model = PericiaPersonagem
    extra = 0


@admin.register(Personagem)
class PersonagemAdmin(admin.ModelAdmin):
    list_display = ["nome", "owner", "raca", "origem"]
    inlines = [NivelClasseInline, PericiaPersonagemInline]


admin.site.register(Mesa)
admin.site.register(MagiaConhecida)
admin.site.register(PoderPersonagem)
admin.site.register(ItemInventario)
