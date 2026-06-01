# Tormenta20 — Referência Técnica para Desenvolvimento

Documento gerado a partir do Livro do Jogador (v0.7) para uso no Claude Code.
Contém estrutura de dados, fórmulas e listas de elementos do sistema.

---

## 1. ATRIBUTOS

Seis atributos básicos. Escala de 1 (terrível) a 20+ (extraordinário). Média humana: 10.

| Valor       | Modificador |
|-------------|-------------|
| 1           | –5          |
| 2–3         | –4          |
| 4–5         | –3          |
| 6–7         | –2          |
| 8–9         | –1          |
| 10–11       | 0           |
| 12–13       | +1          |
| 14–15       | +2          |
| 16–17       | +3          |
| 18–19       | +4          |
| 20–21       | +5          |
| 22–23       | +6          |
| A cada +2   | +1          |

### Lista de atributos

| Sigla | Nome          | Aplicações principais                                               |
|-------|---------------|---------------------------------------------------------------------|
| FOR   | Força         | Atletismo, Luta, dano corpo a corpo, arremesso, testes de força    |
| DES   | Destreza      | Defesa, Acrobacia, Cavalgar, Furtividade, Iniciativa, Ladinagem, Pilotagem, Pontaria, Reflexos |
| CON   | Constituição  | Pontos de vida, Fortitude                                           |
| INT   | Inteligência  | Conhecimento, Guerra, Investigação, Misticismo, Nobreza, Ofício; +perícias treinadas bônus |
| SAB   | Sabedoria     | Cura, Intuição, Percepção, Religião, Sobrevivência, Vontade        |
| CAR   | Carisma       | Adestramento, Atuação, Diplomacia, Enganação, Intimidação, Jogatina |

### Geração de atributos

- **Dados:** rola 4d6, descarta o menor, soma os 3 restantes. Repete 6 vezes. Se a soma dos modificadores não for pelo menos +6, pode rolar tudo novamente.
- **Compra por pontos:** 20 pontos. Custo: valor 8 = –2pts, 9 = –1pt, 10 = 0, 11 = 1pt, 12 = 2pts, 13 = 3pts, 14 = 4pts, 15 = 6pts, 16 = 8pts, 17 = 11pts, 18 = 14pts.

---

## 2. NÍVEL E PROGRESSÃO

Nível de 1 a 20. Nível de personagem = soma dos níveis de todas as classes (multiclasse é permitido).

| Nível | XP necessário | Bônus de Perícia (treinada/não treinada) |
|-------|---------------|------------------------------------------|
| 1º    | 0             | +2 / +0                                 |
| 2º    | 1.000         | +3 / +1                                 |
| 3º    | 3.000         | +3 / +1                                 |
| 4º    | 6.000         | +4 / +2                                 |
| 5º    | 10.000        | +4 / +2                                 |
| 6º    | 15.000        | +5 / +3                                 |
| 7º    | 21.000        | +7 / +3                                 |
| 8º    | 28.000        | +8 / +4                                 |
| 9º    | 36.000        | +8 / +4                                 |
| 10º   | 45.000        | +9 / +5                                 |
| 11º   | 55.000        | +9 / +5                                 |
| 12º   | 66.000        | +10 / +6                                |
| 13º   | 78.000        | +10 / +6                                |
| 14º   | 91.000        | +11 / +7                                |
| 15º   | 105.000       | +13 / +7                                |
| 16º   | 120.000       | +14 / +8                                |
| 17º   | 136.000       | +14 / +8                                |
| 18º   | 153.000       | +15 / +9                                |
| 19º   | 171.000       | +15 / +9                                |
| 20º   | 190.000       | +16 / +10                               |

**Patamares:** Iniciante (1–4), Veterano (5–10), Campeão (11–16), Lenda (17–20).

---

## 3. CARACTERÍSTICAS DERIVADAS

### Pontos de Vida (PV)

```
PV_inicial = PV_classe_nivel1 + mod_CON
PV_por_nivel = PV_classe_por_nivel + mod_CON (mínimo 1 PV por nível)
```

- Ao 0 PV ou menos: personagem cai inconsciente e sangrando.
- Recuperação por descanso (8h): 1 PV por nível de personagem (condições normais).
- Condições ruins: metade do nível (mínimo 1). Condições confortáveis: dobro. Luxuosas: triplo.

### Pontos de Mana (PM)

```
PM_total = soma dos PM de cada classe (PM_classe x nível_na_classe)
```

- Ao 0 PM: sem penalidades, mas não pode ativar habilidades com custo em PM.
- Recuperação por descanso (8h): 1 PM por nível de personagem.
- Custo variável máximo por uso: igual ao nível na classe que fornece a habilidade.
- Custo nunca reduz abaixo de 1 PM por efeitos de desconto.

### Defesa

```
Defesa = 10 + mod_DES + bônus_armadura + bônus_escudo + outros
```

Nota: sem componente de ½ nível na fórmula base. Habilidades específicas de classe podem somar bônus adicionais.

### Bônus de Perícia

```
Bônus de perícia (não treinada) = ½ nível (arredondado para baixo) + mod_atributo_chave
Bônus de perícia (treinada)     = ½ nível + mod_atributo_chave + bônus_de_treinamento
```

| Nível         | Bônus de treinamento |
|---------------|----------------------|
| 1º ao 6º      | +2                   |
| 7º ao 14º     | +4                   |
| 15º ao 20º    | +6                   |

### Teste de Resistência de Magia

```
CD = 10 + ½ nível_do_conjurador + mod_atributo_chave
```

### Carga e Levantamento

```
Carga máxima = Força x 3 (em kg ou unidades do sistema)
Levantar     = Força x 10
```

---

## 4. PERÍCIAS

Fórmula: `½ nível + mod_atributo + bônus_treinamento + outros`

| Perícia        | Atributo | Só Treinada | Penalidade Armadura |
|----------------|----------|-------------|----------------------|
| Acrobacia      | DES      | não         | sim                  |
| Adestramento   | CAR      | sim         | não                  |
| Atletismo      | FOR      | não         | não                  |
| Atuação        | CAR      | não         | não                  |
| Cavalgar       | DES      | não         | não                  |
| Conhecimento   | INT      | sim         | não                  |
| Cura           | SAB      | não         | não                  |
| Diplomacia     | CAR      | não         | não                  |
| Enganação      | CAR      | não         | não                  |
| Fortitude      | CON      | não         | não                  |
| Furtividade    | DES      | não         | sim                  |
| Guerra         | INT      | sim         | não                  |
| Iniciativa     | DES      | não         | não                  |
| Intimidação    | CAR      | não         | não                  |
| Intuição       | SAB      | não         | não                  |
| Investigação   | INT      | não         | não                  |
| Jogatina       | CAR      | sim         | não                  |
| Ladinagem      | DES      | sim         | sim                  |
| Luta           | FOR      | não         | não                  |
| Misticismo     | INT      | sim         | não                  |
| Nobreza        | INT      | sim         | não                  |
| Ofício         | INT      | sim         | não                  |
| Percepção      | SAB      | não         | não                  |
| Pilotagem      | DES      | sim         | não                  |
| Pontaria       | DES      | não         | não                  |
| Reflexos       | DES      | não         | não                  |
| Religião       | SAB      | sim         | não                  |
| Sobrevivência  | SAB      | não         | não                  |
| Vontade        | SAB      | não         | não                  |

**Ofício** aceita especialização livre (ex: Ofício - alquimia, culinária, minerador, fazendeiro).

Perícias extras por Inteligência: número de perícias treinadas adicionais = bônus de INT (não precisam ser da classe).

---

## 5. RAÇAS

### Raças Comuns

**Humano**
- Modificadores: +2 em três atributos diferentes (à escolha)
- Versátil: treinado em 2 perícias à escolha (pode trocar uma por um poder geral)
- Tamanho: Médio | Deslocamento: 9m

**Anão**
- Modificadores: CON +4, SAB +2, DES –2
- Conhecimento das Rochas: visão no escuro, +2 em Percepção e Sobrevivência no subterrâneo
- Devagar e Sempre: deslocamento 6m, mas não reduzido por armadura ou excesso de carga
- Duro como Pedra: +3 PV no 1º nível, +1 PV por nível seguinte
- Tradição de Heredrimm: machados, martelos, marretas e picaretas são armas simples; +2 em ataques com elas
- Tamanho: Médio | Deslocamento: 6m

**Dahllan**
- Modificadores: SAB +4, DES +2, INT –2
- Amiga das Plantas: pode lançar Controlar Plantas (atributo-chave SAB)
- Armadura de Allihanna: ação de movimento + 1 PM → +2 Defesa até fim da cena
- Empatia Selvagem: comunica-se com animais; pode usar Adestramento com eles
- Tamanho: Médio | Deslocamento: 9m | Somente femininas

**Elfo**
- Modificadores: INT +4, DES +2, CON –2
- Graça de Glórienn: deslocamento 12m
- Herança Feérica: +1 PM por nível
- Sentidos Élficos: visão na penumbra, +2 em Misticismo e Percepção
- Tamanho: Médio | Deslocamento: 12m

**Goblin**
- Modificadores: DES +4, INT +2, CAR –2
- Engenhoso: sem penalidade por não usar kits; +2 com o kit
- Espelunqueiro: visão no escuro, deslocamento de escalada igual ao terrestre
- Peste Esguia: tamanho Pequeno, deslocamento se mantém 9m
- Rato das Ruas: +2 em Fortitude; recuperação de PV e PM nunca inferior ao nível
- Tamanho: Pequeno | Deslocamento: 9m

**Lefou**
- Modificadores: +2 em três atributos diferentes (exceto CAR), CAR –2
- Cria da Tormenta: tipo monstro; +5 em resistências contra efeitos de lefeu e da Tormenta
- Deformidade: +2 em duas perícias à escolha (cada bônus conta como poder da Tormenta)
- Tamanho: varia conforme raça dos pais | Deslocamento: varia

**Minotauro**
- Modificadores: FOR +4, CON +2, SAB –2
- Chifres: ataque natural 1d6, crítico x2, perfuração; gasta 1 PM por ataque extra
- Couro Rígido: +1 na Defesa
- Faro: não fica desprevenido; apenas camuflagem (não total) contra inimigos que não vê
- Medo de Altura: abalado quando adjacente a quedas de 3m ou mais
- Tamanho: Grande | Deslocamento: 9m

**Qareen**
- Modificadores: CAR +4, INT +2, SAB –2
- Desejos: –1 PM ao lançar magia atendendo a um pedido feito desde o último turno
- Resistência Elemental: resistência 10 a um tipo de dano (conforme ascendência)
- Tatuagem Mística: pode lançar uma magia de 1º círculo à escolha (atributo-chave CAR)
- Tamanho: Médio | Deslocamento: 9m

### Raças Extras

**Golem**
- Modificadores: FOR +4, CON +2, CAR –2
- Canalizar Reparos: ação completa, gasta PM → recupera 5 PV por PM
- Chassi Metálico: +5 Defesa; deslocamento 6m; –2 penalidade de armadura; conta como armadura leve
- Criatura Artificial: tipo construto; visão no escuro; imune a doenças, fadiga, sangramento, venenos; não respira/come/dorme; não recupera PV por descanso; não se beneficia de magias de cura
- Espírito Elemental: imune a um tipo de energia (fogo, frio, ácido ou eletricidade); dano desse tipo o cura
- Sem Origem: não escolhe origem
- Tamanho: Médio | Deslocamento: 6m

**Hynne**
- Modificadores: DES +4, CAR +2, FOR –2
- Arremessador: dano aumenta em um passo com fundas e armas de arremesso
- Pequeno e Rechonchudo: tamanho Pequeno, deslocamento 6m; +2 Enganação; usa DES para Atletismo
- Sorte Salvadora: gasta 1 PM para rolar novamente um teste de resistência
- Tamanho: Pequeno | Deslocamento: 6m

**Kliren**
- Modificadores: INT +4, CAR +2, FOR –2
- Híbrido: treinado em 1 perícia à escolha
- Lógica Gnômica: gasta 2 PM para substituir o modificador de atributo por INT em qualquer teste
- Ossos Frágeis: sofre +1 ponto de dano por dado de dano de impacto
- Vanguardista: proficiência com armas de fogo; +2 em um Ofício à escolha
- Tamanho: Médio | Deslocamento: 9m

**Medusa**
- Modificadores: CAR +4, DES +2
- Cria de Megalokk: tipo monstro
- Natureza Venenosa: resistência a veneno 5; ação de movimento + 1 PM → envenena arma (1d12 dano de veneno adicional)
- Olhar Atordoante: ação de movimento + 1 PM → Fortitude (CD CAR) ou atordoado por 1 rodada
- Tamanho: Médio | Deslocamento: 9m

**Osteon**
- Modificadores: +2 em três atributos diferentes (exceto CON), CON –2
- Armadura Óssea: resistência a corte, frio e perfuração 5
- Memória Póstuma: treinado em 1 perícia ou 1 poder geral (ou habilidade de raça anterior)
- Natureza Esquelética: tipo morto-vivo; visão no escuro; imune a doenças, fadiga, sangramento, venenos; magias de cura causam dano; dano de trevas cura PV
- Tamanho: Médio | Deslocamento: 9m

**Sereia/Tritão**
- Modificadores: +2 em três atributos diferentes
- Canção dos Mares: pode lançar 2 das magias (Amedrontar, Comandar, Despedaçar, Enfeitiçar, Hipnotismo, Sono) com atributo-chave CAR
- Mestre do Tridente: tridente é arma simples; dano com lanças e tridentes aumenta um passo
- Transformação Anfíbia: respira na água; cauda → natação 12m; em terra, pernas → deslocamento 9m; sem contato com água por 1+ dia não recupera PM até voltar
- Tamanho: Médio

**Sílfide**
- Modificadores: DES +4, CAR +2, FOR –4
- Asas de Borboleta: tamanho Minúsculo; flutua a 1,5m do chão (deslocamento 9m); ignora terreno difícil; imune a dano por queda; gasta 1 PM/rodada para voar 12m
- Espírito da Natureza: tipo espírito; visão na penumbra; fala com animais
- Magia das Fadas: pode lançar 2 das magias (Criar Ilusão, Enfeitiçar, Luz, Sono) com atributo-chave CAR
- Tamanho: Minúsculo | Deslocamento: 9m (voo)

**Suraggel**
- Aggelus: SAB +4, CAR +2
- Sulfure: DES +4, INT +2
- Herança Divina: tipo espírito; visão no escuro
- Luz Sagrada (Aggelus): +2 Diplomacia e Intuição; pode lançar Luz (divina, atributo-chave CAR)
- Sombras Profanas (Sulfure): +2 Enganação e Furtividade; pode lançar Escuridão (atributo-chave INT)
- Tamanho: Médio | Deslocamento: 9m

**Trog**
- Modificadores: CON +4, FOR +2, INT –2
- Mau Cheiro: ação padrão + 2 PM → Fortitude contra veneno (CD CON) ou enjoado por 1d6 rodadas em alcance curto
- Mordida: ataque natural 1d6, crítico x2, perfuração; gasta 1 PM por ataque extra
- Reptiliano: tipo monstro; visão no escuro; +1 Defesa; +5 Furtividade sem armadura/roupas pesadas
- Sangue Frio: +1 ponto de dano por dado de frio sofrido
- Tamanho: Médio | Deslocamento: 9m

---

## 6. CLASSES

### Resumo de PV, PM e Perícias por Classe

| Classe     | PV inicial | PV/nível | PM/nível | Perícias fixas                        | Qtd extra | Proficiências                         |
|------------|-----------|---------|---------|---------------------------------------|-----------|---------------------------------------|
| Arcanista  | 8+CON     | 2+CON   | 6       | Misticismo, Vontade                   | +1        | Nenhuma                               |
| Bárbaro    | 24+CON    | 6+CON   | 3       | Fortitude, Luta                       | +4        | Armas marciais, escudos               |
| Bardo      | 12+CON    | 3+CON   | 4       | Atuação, Reflexos                     | +6        | Armas marciais                        |
| Bucaneiro  | 16+CON    | 4+CON   | 3       | Luta ou Pontaria, Reflexos            | +4        | Armas marciais                        |
| Caçador    | 16+CON    | 4+CON   | 4       | Luta ou Pontaria, Sobrevivência       | +4        | Armas marciais, escudos               |
| Cavaleiro  | 20+CON    | 5+CON   | 3       | Fortitude, Luta                       | +2        | Armas marciais, arm. pesadas, escudos |
| Clérigo    | 16+CON    | 4+CON   | 5       | Religião, Vontade                     | +2        | Arm. pesadas, escudos                 |
| Druida     | 16+CON    | 4+CON   | 4       | Sobrevivência, Vontade                | +4        | Escudos                               |
| Guerreiro  | 20+CON    | 5+CON   | 3       | Luta ou Pontaria, Fortitude           | +2        | Armas marciais, arm. pesadas, escudos |
| Inventor   | 12+CON    | 3+CON   | 4       | Ofício, Vontade                       | +4        | Nenhuma                               |
| Ladino     | 12+CON    | 3+CON   | 4       | Ladinagem, Reflexos                   | +8        | Nenhuma                               |
| Lutador    | 20+CON    | 5+CON   | 3       | Fortitude, Luta                       | +4        | Nenhuma                               |
| Nobre      | 16+CON    | 4+CON   | 4       | Diplomacia ou Intimidação             | +4        | Armas marciais, arm. leves/médias     |
| Paladino   | 20+CON    | 5+CON   | 3       | Luta, Vontade                         | +2        | Armas marciais, arm. pesadas, escudos |

### Notas de Multiclasse

- Nível de personagem = soma de todos os níveis de classe.
- Ao entrar em nova classe, ganha PV como nível subsequente (não inicial).
- PM somam-se entre todas as classes.
- Perícias treinadas e proficiências da nova classe não são ganhas ao entrar nela.

### Atributo-chave por Caminho Mágico

| Classe / Caminho  | Atributo-chave |
|-------------------|----------------|
| Arcanista – Mago  | INT            |
| Arcanista – Bruxo | INT            |
| Arcanista – Feiticeiro | CAR       |
| Bardo             | CAR            |
| Clérigo           | SAB            |
| Druida            | SAB            |
| Paladino          | CAR (Golpe Divino e habilidades) |

---

## 7. ORIGENS

Cada origem fornece itens iniciais e uma lista de benefícios. O personagem escolhe 2 benefícios (perícias ou poderes gerais). Cada origem tem um poder exclusivo que só pode ser escolhido por personagens com ela.

| Origem               | Benefícios disponíveis                                                    |
|----------------------|---------------------------------------------------------------------------|
| Acólito              | Cura, Religião, Vontade; Curandeiro, Membro da Igreja, Vontade de Ferro  |
| Amigo dos Animais    | Adestramento, Cavalgar; Amigo Especial, Parceiro Animal                   |
| Amnésico             | 1 perícia e 1 poder (escolhidos pelo mestre) + Lembranças Graduais        |
| Aristocrata          | Diplomacia, Enganação, Nobreza; Comandar, Sangue Azul                     |
| Artesão              | Ofício, Vontade; Frutos do Trabalho, Sortudo                              |
| Artista              | Atuação, Enganação; Atraente, Dom Artístico, Sortudo, Torcida             |
| Assistente de Lab.   | Ofício (alquimia), Misticismo; Esse Cheiro..., Venefício, 1 poder da Tormenta |
| Batedor              | Furtividade, Percepção, Sobrevivência; À Prova de Tudo, Estilo de Disparo, Sentidos Aguçados |
| Capanga              | Luta, Intimidação; Confissão, 1 poder de combate                          |
| Charlatão            | Enganação, Jogatina; Aparência Inofensiva, Alpinista Social, Sortudo      |
| Circense             | Acrobacia, Atuação, Reflexos; Acrobático, Parceiro Animal, Truque de Mágica |
| Criminoso            | Enganação, Furtividade, Ladinagem; Punguista, Venefício                   |
| Curandeiro           | Cura, Vontade; Curandeiro, Médico de Campo, Venefício                     |
| Eremita              | Misticismo, Religião, Sobrevivência; Busca Interior, Lobo Solitário       |
| Escravo              | Atletismo, Fortitude, Furtividade; Desejo de Liberdade, Vitalidade        |
| Estudioso            | Conhecimento, Guerra, Misticismo; Aparência Inofensiva, Palpite Fundamentado |
| Fazendeiro           | Adestramento, Ofício (fazendeiro), Sobrevivência; Água no Feijão, Parceiro Animal |
| Forasteiro           | Cavalgar, Pilotagem, Sobrevivência; Cultura Exótica, Lobo Solitário       |
| Gladiador            | Atuação, Luta; Atraente, Pão e Circo, Torcida, 1 poder de combate        |
| Guarda               | Investigação, Luta, Percepção; Detetive, Investigador, 1 poder de combate |
| Herdeiro             | Misticismo, Nobreza, Ofício; Herança                                      |
| Herói Camponês       | Adestramento, Ofício; Amigo dos Plebeus, Parceiro Animal, Surto Heroico, Torcida |
| Marujo               | Atletismo, Jogatina, Pilotagem; Acrobático, Passagem de Navio             |
| Mateiro              | Atletismo, Furtividade, Sobrevivência; Lobo Solitário, Sentidos Aguçados, Vendedor de Carcaças |
| Membro de Guilda     | Diplomacia, Enganação, Misticismo, Ofício; Foco em Perícia, Rede de Contatos |
| Mercador             | Diplomacia, Intuição, Ofício; Negociação, Proficiência, Sortudo           |
| Minerador            | Atletismo, Fortitude, Ofício (minerador); Ataque Poderoso, Escavador, Sentidos Aguçados |
| Nômade               | Cavalgar, Pilotagem, Sobrevivência; Lobo Solitário, Mochileiro, Parceiro Animal |
| Pivete               | Furtividade, Iniciativa, Ladinagem; Acrobático, Aparência Inofensiva, Quebra-Galho |
| Refugiado            | Fortitude, Reflexos, Vontade; Estoico, Vontade de Ferro                  |
| Seguidor             | Adestramento, Ofício; Antigo Mestre, Proficiência, Surto Heroico          |
| Selvagem             | Percepção, Reflexos, Sobrevivência; Lobo Solitário, Vida Rústica, Vitalidade |
| Soldado              | Fortitude, Guerra, Luta, Pontaria; Influência Militar, 1 poder de combate |
| Taverneiro           | Diplomacia, Jogatina, Ofício (culinária); Gororoba, Proficiência, Vitalidade |
| Trabalhador          | Atletismo, Fortitude; Atlético, Esforçado                                 |

---

## 8. DEUSES

| Divindade      | Energia    | Arma preferida        | Poderes Concedidos                                              |
|----------------|------------|----------------------|------------------------------------------------------------------|
| Aharadak       | Negativa   | Corrente de espinhos  | Afinidade com a Tormenta, Percepção Temporal, Rejeição Divina   |
| Allihanna      | Positiva   | Bordão                | Dedo Verde, Descanso Natural, Voz de Allihanna                  |
| Arsenal        | Negativa   | Martelo de guerra     | Conjurar Arma, Coragem Total, Sangue de Ferro                   |
| Azgher         | Positiva   | Cimitarra             | Espada Solar, Habitante do Deserto, Inimigo de Tenebra          |
| Hyninn         | Qualquer   | Adaga                 | Farsa de Hyninn, Forma de Macaco, Golpista Divino               |
| Kallyadranoch  | Negativa   | Lança                 | Aura de Medo, Escamas Dracônicas, Servos do Dragão              |
| Khalmyr        | Positiva   | Espada longa          | Coragem Total, Dom da Verdade, Espada Justiceira                 |
| Lena           | Positiva   | —                     | Ataque Piedoso, Cura Gentil, Curandeira Perfeita                |
| Lin-Wu         | Positiva   | Katana                | Coragem Total, Kiai Divino, Mente Vazia                         |
| Marah          | Positiva   | —                     | Aura de Paz, Palavras de Bondade, Talento Artístico             |
| Megalokk       | Negativa   | Maça                  | Olhar Amedrontador, Urro Divino, Voz de Megalokk               |
| Nimb           | Qualquer   | ?                     | Poder Oculto, Sorte dos Loucos, Transmissão da Loucura          |
| Oceano         | Qualquer   | Tridente              | Anfíbio, Arsenal das Profundezas, Mestre dos Mares              |
| Tanna-Toh      | Qualquer   | Bordão                | Conhecimento Enciclopédico, Mente Analítica, Voz da Civilização |
| Tenebra        | Negativa   | Adaga                 | Carícia Sombria, Manto da Penumbra, Visão nas Trevas            |
| Thwor          | Qualquer   | Machado de guerra     | Fúria Divina, Olhar Amedrontador, Tropas Duyshidakk             |
| Thyatis        | Positiva   | Espada longa          | Dom da Imortalidade, Dom da Profecia, Dom da Verdade            |
| Sszzaas        | Negativa   | Adaga                 | Astúcia da Serpente, Presas de Sszzaas, Sangue Ofídico          |
| Valkaria       | Positiva   | Mangual               | Armas da Ambição, Coragem Total, Liberdade Divina               |
| Wynna          | Qualquer   | Adaga                 | Bênção do Mana, Centelha Mágica, Escudo Mágico, Teurgista Místico |

**Sobre devotos:** personagem deve ser de raça/classe permitida pelo deus. Clérigos são exceção: podem ser devotos de qualquer deus. Devoto de clérigo/druida/paladino recebe todos os poderes concedidos da lista. Outros devotos escolhem um.

---

## 9. MAGIA

### Classificação

- **Tipo:** Arcana (dominada por arcanistas e bardos) ou Divina (clérigos e druidas).
- **Círculo:** 1º ao 5º. Quanto maior, mais poderosa.
- **Escola:** Abjuração, Adivinhação, Convocação, Encantamento, Evocação, Ilusão, Necromancia, Transmutação.

### Custo em PM por Círculo

| Círculo | Custo |
|---------|-------|
| 1º      | 1 PM  |
| 2º      | 3 PM  |
| 3º      | 6 PM  |
| 4º      | 10 PM |
| 5º      | 15 PM |

### Regras de Lançamento

- Exige ação (varia por magia), PM e gestos + palavras mágicas.
- Conjurador amordaçado ou sem uso das mãos não pode lançar.
- Em situação difícil exige teste de Vontade; falha = magia perdida, PM gastos.
- **Armadura e magia arcana:** lançar magia arcana com armadura exige teste de Misticismo (CD 20 + custo PM). Falha = magia não funciona, PM gastos.
- Magias lançadas por habilidades de raça ou poderes não sofrem essa limitação.

### Aprimoramentos

- Permitem gastar PM extras para aumentar o efeito.
- Máximo de PM por lançamento = nível do conjurador na classe.
- Custo nunca reduz abaixo de 1 PM.
- **Truque:** versão custo 0 PM; não combina com aprimoramentos.

### Teste de Resistência

```
CD = 10 + ½ nível + mod_atributo_chave_do_conjurador
```

---

## 10. ESTRUTURA DE DADOS PARA O DJANGO

### Modelagem sugerida (resumo)

**Dados de regra (estáticos, seed via fixtures):**
- `Raca` (nome, mod_for, mod_des, mod_con, mod_int, mod_sab, mod_car, tamanho, deslocamento, descricao_habilidades)
- `Classe` (nome, pv_inicial, pv_por_nivel, pm_por_nivel, qtd_pericias_extra, proficiencias, descricao)
- `PericiaNome` (nome, atributo_chave, somente_treinada, penalidade_armadura)
- `Poder` (nome, tipo, descricao, pre_requisitos)
- `Magia` (nome, circulo, escola, tipo, execucao, alcance, area, duracao, resistencia, custo, descricao)
- `Origem` (nome, itens_iniciais, beneficios_disponiveis, poder_exclusivo)
- `Divindade` (nome, energia, arma_preferida, poderes_concedidos, crenças, restricoes)

**Dados de personagem (instâncias mutáveis):**
- `Personagem` (owner→User, nome, raca→FK, origem→FK, nivel_total, for_val, des_val, con_val, int_val, sab_val, car_val, pv_atual, pm_atual, dinheiro_ts, anotacoes, descricao)
- `NivelClasse` (personagem→FK, classe→FK, nivel) — tabela separada para suportar multiclasse
- `PericiaPersonagem` (personagem→FK, pericia→FK, treinada, outros_bonus)
- `PoderPersonagem` (personagem→FK, poder→FK)
- `MagiaConhecida` (personagem→FK, magia→FK)
- `ItemInventario` (personagem→FK, item→FK, quantidade, equipado)

**Valores derivados → nunca armazenados, sempre calculados:**
- `pv_maximo`: soma de (pv_inicial_da_classe + mod_con) no 1º nível + (pv_por_nivel + mod_con) por nível seguinte
- `pm_maximo`: soma de pm_por_nivel × nível para cada classe
- `defesa`: 10 + mod_des + bônus_armadura + bônus_escudo + outros
- `bonus_pericia(pericia)`: ½ nivel + mod_atributo_chave + (bônus_treinamento se treinada) + outros_bonus
- `bonus_treinamento`: +2 (nível 1–6), +4 (nível 7–14), +6 (nível 15–20)
- `modificador(valor_atributo)`: (valor - 10) // 2 (usando a tabela; a fórmula padrão d20 se aproxima)

---

*Fonte: Tormenta20 Livro do Jogador v0.7 — Jambô Editora. Copyright © 1999–2020 Leonel Caldela, Marcelo Cassaro, Rogerio Saladino, Guilherme Dei Svaldi e J. M. Trevisan. Uso estritamente pessoal.*
