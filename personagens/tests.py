from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from domain.calculo import (
    AtributosPersonagem,
    EntradaPericia,
    bonus_treinamento,
    calcular_defesa,
    calcular_pericia,
    calcular_pv_maximo,
    calcular_pm_maximo,
    modificador,
)
from regras.models import Classe, Pericia
from .models import NivelClasse, Personagem


# ---------------------------------------------------------------------------
# Testes de domínio (sem banco, sem Django)
# ---------------------------------------------------------------------------

class TestModificador(TestCase):
    def test_valores_comuns(self):
        self.assertEqual(modificador(10), 0)
        self.assertEqual(modificador(12), 1)
        self.assertEqual(modificador(8), -1)
        self.assertEqual(modificador(18), 4)
        self.assertEqual(modificador(3), -4)

    def test_bonus_treinamento_por_faixa(self):
        # T20 Cap.2 p.114: +2 (níveis 1-6), +4 (7-14), +6 (15+)
        for nivel in range(1, 7):
            self.assertEqual(bonus_treinamento(nivel), 2)
        for nivel in range(7, 15):
            self.assertEqual(bonus_treinamento(nivel), 4)
        for nivel in range(15, 21):
            self.assertEqual(bonus_treinamento(nivel), 6)


class TestCalculoPericia(TestCase):
    def setUp(self):
        self.atrs = AtributosPersonagem(destreza=14)  # mod +2

    def test_nao_treinada(self):
        # ½ nível(0) + mod DES(+2) = 2
        entrada = EntradaPericia(atributo_base='DES', treinada=False)
        self.assertEqual(calcular_pericia(entrada, self.atrs, nivel_total=1), 2)

    def test_treinada_nivel_1(self):
        # ½ nível(0) + mod DES(+2) + bt(+2) = 4
        entrada = EntradaPericia(atributo_base='DES', treinada=True)
        self.assertEqual(calcular_pericia(entrada, self.atrs, nivel_total=1), 4)

    def test_treinada_nivel_7(self):
        # ½ nível(3) + mod DES(+2) + bt(+4) = 9
        entrada = EntradaPericia(atributo_base='DES', treinada=True)
        self.assertEqual(calcular_pericia(entrada, self.atrs, nivel_total=7), 9)

    def test_nao_treinada_nivel_4(self):
        # ½ nível(2) + mod DES(+2) = 4
        entrada = EntradaPericia(atributo_base='DES', treinada=False)
        self.assertEqual(calcular_pericia(entrada, self.atrs, nivel_total=4), 4)

    def test_outros_bonus(self):
        # ½ nível(0) + mod DES(+2) + bt(+2) + outros(+2) = 6
        entrada = EntradaPericia(atributo_base='DES', treinada=True, outros_bonus=2)
        self.assertEqual(calcular_pericia(entrada, self.atrs, nivel_total=1), 6)

    def test_penalidade_armadura(self):
        # ½ nível(0) + mod DES(+2) - pen(3) = -1
        entrada = EntradaPericia(atributo_base='DES', treinada=False, penalidade_armadura=3)
        self.assertEqual(calcular_pericia(entrada, self.atrs, nivel_total=1), -1)


class TestCalculoDefesa(TestCase):
    def test_base_sem_bonus(self):
        atrs = AtributosPersonagem(destreza=10)  # mod 0
        self.assertEqual(calcular_defesa(atrs), 10)

    def test_com_mod_destreza_e_armadura(self):
        atrs = AtributosPersonagem(destreza=14)  # mod +2
        self.assertEqual(calcular_defesa(atrs, bonus_armadura=4), 16)


class TestCalculoPV(TestCase):
    def test_nivel_1_sem_con(self):
        # pv_inicial=20, pv_por_nivel=5, nivel=1, mod_con=0
        self.assertEqual(calcular_pv_maximo(20, 5, 1, 0), 20)

    def test_nivel_3_com_con(self):
        # 20 + 5*2 + 2*3 = 20 + 10 + 6 = 36
        self.assertEqual(calcular_pv_maximo(20, 5, 3, 2), 36)

    def test_pm_maximo(self):
        self.assertEqual(calcular_pm_maximo(3, 4), 12)


# ---------------------------------------------------------------------------
# Testes de views
# ---------------------------------------------------------------------------

class PersonagemViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('jogador', password='senha123')
        self.outro = User.objects.create_user('outro', password='senha123')
        self.classe = Classe.objects.create(
            nome='Guerreiro', pv_inicial=20, pv_por_nivel=5,
            pm_por_nivel=3, qtd_pericias_treinadas=4,
        )

    def _login(self):
        self.client.login(username='jogador', password='senha123')

    def test_dashboard_requer_login(self):
        resp = self.client.get(reverse('personagens:dashboard'))
        self.assertRedirects(resp, '/accounts/login/?next=/')

    def test_dashboard_vazio(self):
        self._login()
        resp = self.client.get(reverse('personagens:dashboard'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Novo Personagem')

    def test_criar_personagem(self):
        self._login()
        data = {
            'nome': 'Alaric',
            'raca': '', 'origem': '', 'divindade': '',
            'forca': 16, 'destreza': 12, 'constituicao': 14,
            'inteligencia': 10, 'sabedoria': 8, 'carisma': 10,
            'pv_atual': 0, 'pm_atual': 0, 'dinheiro': '0.00',
            'anotacoes': '',
            # formset de niveis vazio
            'nivelclasse_set-TOTAL_FORMS': 1,
            'nivelclasse_set-INITIAL_FORMS': 0,
            'nivelclasse_set-MIN_NUM_FORMS': 0,
            'nivelclasse_set-MAX_NUM_FORMS': 1000,
            'nivelclasse_set-0-classe': self.classe.pk,
            'nivelclasse_set-0-nivel': 1,
            'nivelclasse_set-0-DELETE': '',
        }
        resp = self.client.post(reverse('personagens:criar'), data)
        self.assertEqual(Personagem.objects.filter(owner=self.user).count(), 1)
        p = Personagem.objects.get(owner=self.user)
        self.assertRedirects(resp, reverse('personagens:detalhe', args=[p.pk]))

    def test_detalhe_mostra_derivados(self):
        self._login()
        p = Personagem.objects.create(
            owner=self.user, nome='Alaric',
            forca=16, destreza=12, constituicao=14,
            inteligencia=10, sabedoria=8, carisma=10,
        )
        NivelClasse.objects.create(personagem=p, classe=self.classe, nivel=1)
        resp = self.client.get(reverse('personagens:detalhe', args=[p.pk]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Defesa')
        self.assertContains(resp, 'Pontos de Vida')

    def test_outro_usuario_nao_acessa_personagem(self):
        self._login()
        p = Personagem.objects.create(owner=self.outro, nome='Intruso')
        resp = self.client.get(reverse('personagens:detalhe', args=[p.pk]))
        self.assertEqual(resp.status_code, 404)

    def test_toggle_pericia(self):
        self._login()
        p = Personagem.objects.create(owner=self.user, nome='Alaric')
        NivelClasse.objects.create(personagem=p, classe=self.classe, nivel=1)
        per = Pericia.objects.create(nome='Atletismo', atributo_base='FOR')
        url = reverse('personagens:toggle_pericia', args=[p.pk, per.pk])
        resp = self.client.post(url)
        self.assertEqual(resp.status_code, 200)
        from .models import PericiaPersonagem
        pp = PericiaPersonagem.objects.get(personagem=p, pericia=per)
        self.assertTrue(pp.treinada)
        # segundo toggle desmarca
        self.client.post(url)
        pp.refresh_from_db()
        self.assertFalse(pp.treinada)
