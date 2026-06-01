"""
Módulo de domínio puro — sem imports do Django, sem acesso ao banco.
Todas as funções recebem dados primitivos e retornam valores calculados.
Isso torna os cálculos testáveis sem banco e reutilizáveis fora do Django.

Fontes: T20 v0.7, Capítulo 1 (Construção) e Capítulo 2 (Perícias & Poderes).
"""
from dataclasses import dataclass


def modificador(valor: int) -> int:
    """Modificador de atributo T20: (valor - 10) // 2."""
    return (valor - 10) // 2


def bonus_treinamento(nivel_total: int) -> int:
    """
    Bônus fixo por ser treinado numa perícia (T20, Cap. 2, p.114):
      níveis  1–6  → +2
      níveis  7–14 → +4
      níveis 15–20 → +6
    Este bônus é somado sobre o ½ nível + mod atributo base.
    """
    if nivel_total >= 15:
        return 6
    if nivel_total >= 7:
        return 4
    return 2


def meio_nivel(nivel_total: int) -> int:
    """½ nível arredondado para baixo, mínimo 0."""
    return nivel_total // 2


@dataclass
class AtributosPersonagem:
    forca: int = 10
    destreza: int = 10
    constituicao: int = 10
    inteligencia: int = 10
    sabedoria: int = 10
    carisma: int = 10
    # modificadores de raça (somados ao base)
    mod_raca_forca: int = 0
    mod_raca_destreza: int = 0
    mod_raca_constituicao: int = 0
    mod_raca_inteligencia: int = 0
    mod_raca_sabedoria: int = 0
    mod_raca_carisma: int = 0

    def total(self, atributo: str) -> int:
        base = getattr(self, atributo)
        raca = getattr(self, f"mod_raca_{atributo}", 0)
        return base + raca

    def mod(self, atributo: str) -> int:
        return modificador(self.total(atributo))


@dataclass
class EntradaPericia:
    atributo_base: str  # "FOR", "DES", "CON", "INT", "SAB", "CAR"
    treinada: bool
    outros_bonus: int = 0
    penalidade_armadura: int = 0


_ATRIBUTO_MAP = {
    "FOR": "forca", "DES": "destreza", "CON": "constituicao",
    "INT": "inteligencia", "SAB": "sabedoria", "CAR": "carisma",
}


def calcular_pericia(entrada: EntradaPericia, atrs: AtributosPersonagem, nivel_total: int) -> int:
    """
    Bônus de perícia = ½ nível + mod atributo-chave [+ bônus de treinamento se treinada]
                     + outros bônus - penalidade de armadura.

    Fórmula: T20 Cap. 2, p.114.
    Bônus de treinamento: +2 (níveis 1-6), +4 (7-14), +6 (15+).
    """
    mod_atr = atrs.mod(_ATRIBUTO_MAP[entrada.atributo_base])
    bt = bonus_treinamento(nivel_total) if entrada.treinada else 0
    return meio_nivel(nivel_total) + mod_atr + bt + entrada.outros_bonus - entrada.penalidade_armadura


def calcular_defesa(atrs: AtributosPersonagem, bonus_armadura: int = 0, outros: int = 0) -> int:
    """
    Defesa = 10 + mod Destreza + bônus de armadura + bônus de escudo + outros.
    T20 Cap. 1, p.XX — "Sua Defesa é igual a 10 + seu modificador de Destreza + seu bônus de armadura e escudo."
    """
    return 10 + atrs.mod("destreza") + bonus_armadura + outros


def calcular_pv_maximo(
    pv_inicial_classe: int,
    pv_por_nivel: int,
    nivel: int,
    mod_con: int,
    is_primaria: bool = True,
) -> int:
    """
    PV máximo por classe (T20 Cap.1):
    - Classe primária:    pv_inicial + pv_por_nivel * (nivel-1) + mod_con * nivel
    - Classe secundária:  pv_por_nivel * nivel + mod_con * nivel
    Em multiclasse, somar o resultado de cada NivelClasse.
    """
    if is_primaria:
        return pv_inicial_classe + pv_por_nivel * (nivel - 1) + mod_con * nivel
    return pv_por_nivel * nivel + mod_con * nivel


def calcular_pm_maximo(pm_por_nivel: int, nivel: int) -> int:
    """PM máximo = pm_por_nivel * nivel. Em multiclasse, soma os PM de cada classe."""
    return pm_por_nivel * nivel
