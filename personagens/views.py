import json

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView

from domain.calculo import (
    AtributosPersonagem,
    EntradaPericia,
    calcular_defesa,
    calcular_pericia,
    calcular_pm_maximo,
    calcular_pv_maximo,
    meio_nivel,
    modificador,
)
from regras.models import Classe, Pericia, Raca
from .forms import NivelClasseFormSet, PersonagemForm
from .models import PericiaPersonagem, Personagem


def _racas_json():
    return json.dumps([
        {
            'id': r.pk, 'nome': r.nome,
            'mod_forca': r.mod_forca, 'mod_destreza': r.mod_destreza,
            'mod_constituicao': r.mod_constituicao, 'mod_inteligencia': r.mod_inteligencia,
            'mod_sabedoria': r.mod_sabedoria, 'mod_carisma': r.mod_carisma,
            'deslocamento': r.deslocamento, 'descricao': r.descricao,
        }
        for r in Raca.objects.all()
    ])


def _classes_json():
    return json.dumps([
        {
            'id': c.pk, 'nome': c.nome,
            'pv_inicial': c.pv_inicial, 'pv_por_nivel': c.pv_por_nivel,
            'pm_por_nivel': c.pm_por_nivel,
            'qtd_pericias_treinadas': c.qtd_pericias_treinadas,
            'descricao': c.descricao,
            'pericias_disponiveis': [
                {'id': p.pk, 'nome': p.nome, 'atributo_base': p.atributo_base}
                for p in c.pericias_disponiveis.all()
            ],
        }
        for c in Classe.objects.prefetch_related('pericias_disponiveis').all()
    ])


def _pericias_json():
    from regras.models import Pericia as P
    return json.dumps([
        {'id': p.pk, 'nome': p.nome, 'atributo_base': p.atributo_base}
        for p in P.objects.all()
    ])


def _origens_json():
    from regras.models import Origem
    return json.dumps([
        {
            'id': o.pk, 'nome': o.nome, 'descricao': o.descricao,
            'pericias_disponiveis': [
                {'id': p.pk, 'nome': p.nome, 'atributo_base': p.atributo_base}
                for p in o.pericias_disponiveis.all()
            ],
        }
        for o in Origem.objects.prefetch_related('pericias_disponiveis').all()
    ])


def _divindades_json():
    from regras.models import Divindade
    return json.dumps([
        {'id': d.pk, 'nome': d.nome, 'portfolio': d.portfolio}
        for d in Divindade.objects.all()
    ])


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------

class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        super().form_valid(form)
        login(self.request, self.object)
        return redirect('personagens:dashboard')


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

@login_required
def dashboard(request):
    personagens = Personagem.objects.filter(owner=request.user).select_related('raca', 'origem')
    return render(request, 'personagens/dashboard.html', {'personagens': personagens})


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _salvar_pericias(personagem, ids_selecionados):
    """Marca como treinada apenas as perícias da lista; desmarca o restante."""
    from .models import PericiaPersonagem
    ids = set(int(i) for i in ids_selecionados if i)
    PericiaPersonagem.objects.filter(personagem=personagem).update(treinada=False)
    for pid in ids:
        PericiaPersonagem.objects.update_or_create(
            personagem=personagem, pericia_id=pid,
            defaults={'treinada': True, 'outros_bonus': 0},
        )


# ---------------------------------------------------------------------------
# Personagem CRUD
# ---------------------------------------------------------------------------

class PersonagemCreateView(LoginRequiredMixin, CreateView):
    model = Personagem
    form_class = PersonagemForm
    template_name = 'personagens/personagem_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        if self.request.POST:
            ctx['niveis_formset'] = NivelClasseFormSet(self.request.POST)
        else:
            ctx['niveis_formset'] = NivelClasseFormSet()
        ctx['racas_json'] = _racas_json()
        ctx['classes_json'] = _classes_json()
        ctx['pericias_json'] = _pericias_json()
        ctx['origens_json'] = _origens_json()
        ctx['divindades_json'] = _divindades_json()
        ctx['initial_attrs'] = json.dumps({'forca': 10, 'destreza': 10, 'constituicao': 10,
                                           'inteligencia': 10, 'sabedoria': 10, 'carisma': 10})
        ctx['initial_raca_id'] = ''
        ctx['initial_origem_id'] = ''
        ctx['initial_pericias'] = '[]'
        ctx['is_new'] = True
        return ctx

    def form_valid(self, form):
        form.instance.owner = self.request.user
        self.object = form.save()
        _salvar_pericias(self.object, self.request.POST.getlist('pericias_selecionadas'))
        niveis_fs = NivelClasseFormSet(self.request.POST, instance=self.object)
        if niveis_fs.is_valid():
            niveis_fs.save()
        return redirect('personagens:detalhe', pk=self.object.pk)

    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))


class PersonagemUpdateView(LoginRequiredMixin, UpdateView):
    model = Personagem
    form_class = PersonagemForm
    template_name = 'personagens/personagem_form.html'

    def get_queryset(self):
        return Personagem.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        if self.request.POST:
            ctx['niveis_formset'] = NivelClasseFormSet(self.request.POST, instance=self.object)
        else:
            ctx['niveis_formset'] = NivelClasseFormSet(instance=self.object)
        ctx['racas_json'] = _racas_json()
        ctx['classes_json'] = _classes_json()
        ctx['pericias_json'] = _pericias_json()
        ctx['origens_json'] = _origens_json()
        ctx['divindades_json'] = _divindades_json()
        p = self.object
        ctx['initial_attrs'] = json.dumps({
            'forca': p.forca, 'destreza': p.destreza, 'constituicao': p.constituicao,
            'inteligencia': p.inteligencia, 'sabedoria': p.sabedoria, 'carisma': p.carisma,
        })
        ctx['initial_raca_id'] = p.raca_id or ''
        ctx['initial_origem_id'] = p.origem_id or ''
        treinadas = list(p.pericias.filter(treinada=True).values_list('pericia_id', flat=True))
        ctx['initial_pericias'] = json.dumps(treinadas)
        ctx['is_new'] = False
        return ctx

    def form_valid(self, form):
        self.object = form.save()
        _salvar_pericias(self.object, self.request.POST.getlist('pericias_selecionadas'))
        niveis_fs = NivelClasseFormSet(self.request.POST, instance=self.object)
        if niveis_fs.is_valid():
            niveis_fs.save()
        return redirect('personagens:detalhe', pk=self.object.pk)

    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))


class PersonagemDetailView(LoginRequiredMixin, DetailView):
    model = Personagem
    template_name = 'personagens/personagem_detail.html'

    def get_queryset(self):
        return Personagem.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        p = self.object
        raca = p.raca

        atrs = AtributosPersonagem(
            forca=p.forca, destreza=p.destreza, constituicao=p.constituicao,
            inteligencia=p.inteligencia, sabedoria=p.sabedoria, carisma=p.carisma,
            mod_raca_forca=raca.mod_forca if raca else 0,
            mod_raca_destreza=raca.mod_destreza if raca else 0,
            mod_raca_constituicao=raca.mod_constituicao if raca else 0,
            mod_raca_inteligencia=raca.mod_inteligencia if raca else 0,
            mod_raca_sabedoria=raca.mod_sabedoria if raca else 0,
            mod_raca_carisma=raca.mod_carisma if raca else 0,
        )

        niveis = list(p.niveis.select_related('classe').order_by('pk'))
        nivel_total = sum(nc.nivel for nc in niveis) or 1
        pk_primaria = niveis[0].pk if niveis else None

        pv_max = sum(
            calcular_pv_maximo(
                nc.classe.pv_inicial, nc.classe.pv_por_nivel,
                nc.nivel, atrs.mod('constituicao'),
                is_primaria=(nc.pk == pk_primaria),
            )
            for nc in niveis
        ) if niveis else 0

        pm_max = sum(
            calcular_pm_maximo(nc.classe.pm_por_nivel, nc.nivel)
            for nc in niveis
        ) if niveis else 0

        defesa = calcular_defesa(atrs)

        pericias_db = {pp.pericia_id: pp for pp in p.pericias.select_related('pericia').all()}
        pericias_lista = []
        for per in Pericia.objects.all():
            pp = pericias_db.get(per.pk)
            treinada = pp.treinada if pp else False
            outros = pp.outros_bonus if pp else 0
            entrada = EntradaPericia(
                atributo_base=per.atributo_base,
                treinada=treinada,
                outros_bonus=outros,
            )
            _ATRIBUTO_MAP = {
                'FOR': 'forca', 'DES': 'destreza', 'CON': 'constituicao',
                'INT': 'inteligencia', 'SAB': 'sabedoria', 'CAR': 'carisma',
            }
            mod_atr = atrs.mod(_ATRIBUTO_MAP[per.atributo_base])
            bt = (2 if nivel_total < 7 else 4 if nivel_total < 15 else 6) if treinada else 0
            mn = meio_nivel(nivel_total)
            total = calcular_pericia(entrada, atrs, nivel_total)
            pericias_lista.append({
                'pericia': per,
                'treinada': treinada,
                'total': total,
                'outros_bonus': outros,
                'meio_nivel': mn,
                'mod_atributo': mod_atr,
                'bonus_treinamento': bt,
            })

        atributos = {
            'forca':        (atrs.total('forca'),        atrs.mod('forca')),
            'destreza':     (atrs.total('destreza'),     atrs.mod('destreza')),
            'constituicao': (atrs.total('constituicao'), atrs.mod('constituicao')),
            'inteligencia': (atrs.total('inteligencia'), atrs.mod('inteligencia')),
            'sabedoria':    (atrs.total('sabedoria'),    atrs.mod('sabedoria')),
            'carisma':      (atrs.total('carisma'),      atrs.mod('carisma')),
        }

        ctx.update({
            'atributos': atributos,
            'nivel_total': nivel_total,
            'niveis': niveis,
            'pv_max': pv_max,
            'pm_max': pm_max,
            'defesa': defesa,
            'deslocamento': raca.deslocamento if raca else 9,
            'pericias_lista': pericias_lista,
        })
        return ctx


# ---------------------------------------------------------------------------
# HTMX — toggle de perícia
# ---------------------------------------------------------------------------

@login_required
def toggle_pericia(request, pk, pericia_id):
    personagem = get_object_or_404(Personagem, pk=pk, owner=request.user)
    pericia = get_object_or_404(Pericia, pk=pericia_id)

    pp, _ = PericiaPersonagem.objects.get_or_create(
        personagem=personagem, pericia=pericia,
        defaults={'treinada': False, 'outros_bonus': 0},
    )
    pp.treinada = not pp.treinada
    pp.save()

    raca = personagem.raca
    atrs = AtributosPersonagem(
        forca=personagem.forca, destreza=personagem.destreza,
        constituicao=personagem.constituicao, inteligencia=personagem.inteligencia,
        sabedoria=personagem.sabedoria, carisma=personagem.carisma,
        mod_raca_forca=raca.mod_forca if raca else 0,
        mod_raca_destreza=raca.mod_destreza if raca else 0,
        mod_raca_constituicao=raca.mod_constituicao if raca else 0,
        mod_raca_inteligencia=raca.mod_inteligencia if raca else 0,
        mod_raca_sabedoria=raca.mod_sabedoria if raca else 0,
        mod_raca_carisma=raca.mod_carisma if raca else 0,
    )
    nivel_total = sum(nc.nivel for nc in personagem.niveis.all()) or 1
    entrada = EntradaPericia(
        atributo_base=pericia.atributo_base,
        treinada=pp.treinada,
        outros_bonus=pp.outros_bonus,
    )
    total = calcular_pericia(entrada, atrs, nivel_total)

    return render(request, 'personagens/partials/pericia_row.html', {
        'personagem': personagem,
        'item': {
            'pericia': pericia,
            'treinada': pp.treinada,
            'total': total,
            'outros_bonus': pp.outros_bonus,
        },
    })
