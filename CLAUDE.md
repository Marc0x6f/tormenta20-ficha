# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Criador de fichas de personagem para o RPG **Tormenta20** (T20). Stack: Django 6 + SQLite (dev) / PostgreSQL (prod), templates + HTMX + Alpine.js, sem SPA.

## Commands

```bash
# Ativar venv (sempre necessário)
source .venv/bin/activate

# Servidor de desenvolvimento
python manage.py runserver

# Migrações
python manage.py makemigrations
python manage.py migrate

# Testes
python manage.py test

# Testar um app específico
python manage.py test personagens

# Testar o módulo de domínio (sem banco)
python -m pytest domain/

# Criar superusuário
python manage.py createsuperuser

# Shell com contexto Django
python manage.py shell
```

## Architecture

### Separação fundamental: dados de regra × dados de personagem

**`regras/`** — somente-leitura em runtime. Populado via fixtures/migrations. Contém: `Raca`, `Classe`, `Pericia`, `Poder`, `Magia`, `Item`, `Origem`, `Divindade`. Nunca mutado por ação do usuário.

**`personagens/`** — instâncias mutáveis que referenciam `regras/` por FK. Contém: `Personagem`, `NivelClasse`, `PericiaPersonagem`, `PoderPersonagem`, `MagiaConhecida`, `ItemInventario`, `Mesa`.

Misturar os dois domínios é o erro que força reescrita.

### Módulo de domínio (`domain/calculo.py`)

Toda lógica derivada vive aqui: modificadores de atributo, bônus de treinamento, total de perícia, Defesa, PV/PM máximos. **Zero imports do Django, zero acesso ao banco.** Recebe dataclasses/primitivos, retorna valores. Testável sem banco, reutilizável fora do Django.

Regra crítica: **nunca armazene valores derivados no banco.** Defesa, PV/PM máximos, totais de perícia — sempre calculados em runtime via `domain/calculo.py`. Armazenar derivados garante dessincronização.

### Multiclasse desde o início

`NivelClasse` é uma tabela separada (personagem, classe, nivel). Não existe campo `nivel` direto em `Personagem`. O nível total é `sum(nc.nivel for nc in personagem.niveis.all())`.

### Mesa / compartilhamento

`Mesa` tem `mestre→User` e `membros M2M→User`. Personagens são vinculados via M2M. Não use permissões ad-hoc por personagem.

### HTMX

Use `django_htmx` (já no middleware). Views que recebem requests HTMX (`request.htmx`) retornam partials de template; requests normais retornam a página completa. Não construa uma API REST separada para interações de ficha.

## Key files

| Arquivo | Conteúdo |
|---|---|
| `regras/models.py` | Modelos de regra (imutáveis) |
| `personagens/models.py` | Modelos de personagem (mutáveis) |
| `domain/calculo.py` | Cálculos derivados — puro Python |
| `config/settings.py` | Settings Django (locale pt-br, America/Sao_Paulo) |

## Development phases

1. Auth + CRUD de personagem com atributos e perícias + cálculo automático de derivados
2. Seed de raças/classes/origens + criação guiada
3. Poderes, magias, inventário
4. Mesa/compartilhamento, export PDF

**Não implemente validação de pré-requisitos de poderes/magias na fase 1.** A lógica condicional do T20 é complexa; comece com ficha permissiva.

## Important T20 rules notes

Os valores exatos de bônus de treinamento por nível e a fórmula de Defesa estão em `domain/calculo.py` com comentários explícitos de "verifique no livro". Confirme no livro antes de alterar esses valores — erros de regra são silenciosos.
