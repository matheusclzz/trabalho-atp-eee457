# Avaliação da revisão do Codex (Trabalho 1) — Claude Code, 13/12/2026

Conferi cada apontamento do Codex nos `.pl4`, nos `.lis`, no `comparativo.csv` e no texto do `.docx` atual.
O Codex não rodou nada: ele leu o Word e o histórico do GitHub.

## Veredito por ponto

| # | Apontamento do Codex | Veredito | Evidência |
|---|---|---|---|
| 1 | Separar comando de abertura (120 ms) da interrupção efetiva da falta | **Correto na forma; o resultado já atende** | Ver tabela 1: a fase A (em falta) abre nos dois terminais entre 124,3 e 125,4 ms, ou seja, **104–105 ms após o início do curto**. Depois disso, a corrente na falta cai a um transitório que se amortece (até ~450 A) e a uma corrente residual de 8–41 A induzida pelo circuito 2. Não precisa de rodada de sensibilidade; basta escrever o tempo efetivo. |
| 2a | Faltam valores por fase do C2 no regime pré-falta e o pico do C2 na abertura no Caso D | **Correto** (são lacunas de tabela, não de simulação) | Todos os números já existiam ou foram extraídos agora (tabela 2). Nó de medição: meio do circuito 2 (C2J2, 165 km). |
| 2b | O 0,068 pu é medido no C1, não no C2 | **Correto, mas não é erro** | É a tensão induzida **no circuito desligado pelo circuito são**, que também é pedida. O texto já diz isso. |
| 2c | Simulação com os mútuos desligados | **Coerente, mas fora do enunciado** | Separaria acoplamento de perturbação pela rede. O professor não pede. Não recomendo. |
| 3a | Figura 3 mostra C com transposição de B, texto cita 1,69 pu (que é de C com transposição de A) | **Correto — erro real** | Pico na abertura: C_A 1,684 / 1,693; C_B 1,633 / 1,638. Corrigir texto ou legenda. |
| 3b | Tabela A1 (1,7921) × Tabela 8 (1,63) | **Correto, e a explicação dele está certa** | O 1,7921 é o máximo de 0 a 250 ms e ocorre em **t = 250 ms** (deriva da carga residual do JMarti). Na janela 120–160 ms dá 1,6318 = Tabela 8. Falta dizer a janela na Tabela A1. |
| 3c | 1,27 pu da carga residual (fase C, C com transposição de B) deveria ser 1,26 | **Errado — o Word está certo** | Média de VFIM C em 140–160 ms = **1,2657 → 1,27**. O 1,2649 do `VALIDACAO_relatorio.md` (histórico do chat) era de outro nó (C1J2 = 1,2639 / X0044 = 1,2642). Quem está errado é o histórico, não o relatório. |
| 4a | Picos de D (2,02 / 1,95) são "com Bergeron" | **Já atendido** | Tabela 13 e seção 8.1 já dizem. No máximo repetir na frase da conclusão. |
| 4b | JMarti também dá 0,058 contra 0,028 pu na fase B do corredor 500CST3 (Tabela 11) | **Correto para o corredor, não para o circuito duplo** (confirmado com as rodadas Bergeron, ver seção abaixo) | Corredor: com Bergeron, A e B dão a mesma indução (~0,01 pu), então "B reduz a indução no corredor" é efeito do modelo. Circuito duplo: JMarti e Bergeron coincidem, então a conclusão de C se mantém. |
| 4c | Não atribuir as diferenças de indução entre transposições só ao x0m | **Parcialmente correto** | C_A e C_B têm o mesmo x0m (0,78) e induções de 0,031 e 0,068. A conclusão diz "por isso [x0m maior] as tensões induzidas são as maiores do estudo (até 0,07 pu)". Completar: "o valor depende da transposição (0,031 com a de A, 0,068 com a de B)". |
| 5 | Potência natural: 1.033 MW (CST3) e 1.694 MW (CSH7), +64% | **Correto** | Com Zc do relatório: 500²/243 = 1.029 MW; 500²/148 = 1.689 MW (+64%). Diferença só de arredondamento de Zc. Boa adição na seção 8. |
| 6 | "D eleva todos os picos" → "D apresenta os maiores picos globais" | **Correto** | Fase a fase, D fica abaixo de A-Bergeron em alguns valores: terminal aberto A 1,78 × 1,85 e C 1,83 × 1,86. Aparece em duas frases (seções 8.2 e 9). |
| 7 | Tabela-resumo espelhando o enunciado | Sugestão de forma | Opcional. |

## Tabela 1 — Instantes de abertura (lidos do `.lis` de cada caso II)

| Caso | Fase A em falta: abertura Bateias / Ibiúna (ms) | Todos os polos (ms) | Interrupção efetiva após o início do curto | Pico da corrente na falta 80–120 ms | após 130 ms | 200–250 ms |
|---|---|---|---|---|---|---|
| A | 124,45 / 124,80 | 122,5–129,4 | 104,8 ms | 7.602 A | 389 A | 9 A |
| B | 124,46 / 124,79 | 122,2–129,4 | 104,8 ms | 7.564 A | 383 A | 8 A |
| C (transp. A) | 124,36 / 124,57 | 122,6–129,6 | 104,6 ms | 7.988 A | 92 A | 20 A |
| C (transp. B) | 124,32 / 124,59 | 122,4–129,6 | 104,6 ms | 7.965 A | 69 A | 41 A |
| A-Bergeron | 124,99 / 125,44 | 122,4–129,6 | 105,4 ms | 6.038 A | 399 A | 8 A |
| D | 125,00 / 125,22 | 122,2–130,1 | 105,2 ms | 6.973 A | 447 A | 13 A |

## Tabela 2 — Meio do circuito 2 (C2J2, 165 km), pico por fase A / B / C (pu)

| Caso | Pré-falta 0–20 ms | Durante a falta 20–120 ms | Abertura 120–160 ms | Após a abertura 200–250 ms |
|---|---|---|---|---|
| A | 1,07 / 1,08 / 1,08 | 0,73 / 1,34 / 1,32 | 1,12 / 1,10 / 1,27 | 1,03 / 1,03 / 1,03 |
| B | 1,07 / 1,07 / 1,08 | 0,73 / 1,34 / 1,32 | 1,13 / 1,10 / 1,27 | 1,03 / 1,03 / 1,03 |
| C (transp. A) | 1,09 / 1,10 / 1,09 | 0,75 / 1,42 / 1,43 | 1,22 / 1,25 / 1,33 | 1,03 / 1,05 / 1,04 |
| C (transp. B) | 1,09 / 1,08 / 1,10 | 0,76 / 1,41 / 1,43 | 1,23 / 1,21 / 1,34 | 1,04 / 1,03 / 1,05 |
| A-Bergeron | 1,07 / 1,08 / 1,08 | 0,73 / 1,43 / 1,37 | 1,14 / 1,09 / 1,26 | 1,03 / 1,03 / 1,03 |
| D | 1,13 / 1,15 / 1,14 | 0,79 / 1,64 / 1,57 | 1,17 / 1,20 / 1,35 | 1,05 / 1,07 / 1,06 |

As colunas "durante a falta" e "abertura" batem com o `comparativo.csv`. As colunas "pré-falta" e "após a abertura" são novas.
Para o Caso D, a abertura (1,17 / 1,20 / 1,35) já estava no `comparativo.csv`, mas não na Tabela 12 do Word.

## Mudanças sugeridas no Word (para o chat aplicar)

1. Seção 6.2 / legenda da Figura 2: "ordem de abertura em 120 ms; a fase em falta abre nos dois terminais em 124–125 ms, isto é, a falta é eliminada cerca de 105 ms após o início". O mesmo vale para os casos C e D.
2. Seção 7: trocar "chegam a 1,69 pu (Figura 3)" por "chegam a 1,69 pu com a transposição de A e 1,64 pu com a de B (Figura 3, transposição de B)".
3. Tabela A1: indicar "máximo em 0–250 ms; o valor de 1,79 ocorre no fim da simulação, pela deriva da carga residual do JMarti; na janela de 120–160 ms, 1,63 pu, igual à Tabela 8".
4. Tabela 12 (D): acrescentar a linha "II. Meio do circuito 2 na abertura": A-Bergeron 1,14 / 1,09 / 1,26; D 1,17 / 1,20 / 1,35.
5. Opcional: acrescentar a linha "Meio do circuito 2 antes da falta" às Tabelas 8, 10 e 12 (Tabela 2 acima).
6. Seções 8.2 e 9: trocar "eleva todas as sobretensões" / "elevam todos os picos" por "dá os maiores picos do estudo" (a fase A da energização fica abaixo de A-Bergeron).
7. Seção 8: acrescentar a potência natural, 1.030 MW por circuito na 500CST3 e 1.690 MW na 500CSH7 (+64%), o que caracteriza a LPNE.
8. Conclusão (circuito duplo): "as tensões induzidas são as maiores do estudo e dependem da transposição: 0,031 pu com a de A e 0,068 pu com a de B, com o mesmo x0m".
9. (Substituído pela seção "Rodadas Bergeron de B e C" abaixo.)
10. Não mudar o 1,27 pu da carga residual (C, transposição de B): está certo. Corrigir a nota da Rodada 2 do `VALIDACAO_relatorio.md` (1,2649 era de outro nó).

## Rodadas Bergeron de B e C (13/12/2026, a pedido do Matheus)

Rodei B, C com transposição de A e C com transposição de B também com Bergeron (o A-Bergeron já existia). A montagem e as janelas de leitura são as mesmas dos casos JMarti: 34 fechamentos no item I e o mesmo curto no item II.
Os scripts são `scripts/rodar_t1.py` (casos `B_berg`, `C_A_berg`, `C_B_berg`) e `scripts/sensibilidade_C_bergeron.py`.
Os resultados estão em `sensibilidade_C_bergeron.csv` e nas pastas `caso_*_berg`.

Teste isolado de 55 km do circuito duplo (o "—" da Tabela 11): Bergeron 0,119 / 0,046 / 0,039; JMarti 0,126 / 0,051 / 0,036; calculado à mão 0,114 / 0,045 / 0,059.
Os dois modelos concordam no circuito duplo. O defeito do JMarti aparece só nos corredores planos (CST3 e CSH7).

**Tensão induzida no circuito desligado (maior fase, pu)**

| | A | B | C (transp. A) | C (transp. B) |
|---|---|---|---|---|
| Antes do fechamento: JMarti | 0,016 | 0,009 | 0,028 | 0,061 |
| Antes do fechamento: Bergeron | 0,009 | 0,010 | 0,029 | 0,057 |
| 60 Hz após a abertura: JMarti | 0,019 | 0,009 | 0,031 | 0,068 |
| 60 Hz após a abertura: Bergeron | 0,010 | 0,011 | 0,031 | 0,065 |

O que muda nas conclusões:
1. **Corredor a 40 m.** Com Bergeron, A e B dão a mesma indução (~0,01 pu). A frase "no corredor, os ciclos distintos (B) reduzem a indução" precisa sair: a diferença entre A e B no JMarti (0,019 × 0,009) vem do defeito do JMarti nessa geometria. Correto: "no corredor, a indução é de cerca de 0,01 pu com as duas transposições".
2. **Circuito duplo: confirmado.** A transposição de B dobra a indução (0,031 → 0,065–0,068) nos dois modelos.
3. **Regime de 60 Hz do circuito são durante a falta.** É igual nos dois modelos (diferença ≤ 0,004 pu): B 1,11 / 1,26; C_A 1,28 / 1,33; C_B 1,25 / 1,34.
   Os picos do circuito são durante a falta mudam até 0,12 pu (B: 1,34 → 1,46), porque o Bergeron amortece menos. Com Bergeron, a vantagem de C sobre o corredor nesses picos cai de ~0,09 para ~0,03 pu.
   A frase "as fases sãs sobem mais no circuito duplo" deve se apoiar na componente de 60 Hz (1,25–1,28 contra 1,11–1,13 na fase B), que não depende do modelo.
4. **Picos de manobra.** O Bergeron dá até +0,05 pu na energização (C_A: 1,96 → 2,01). Na abertura, a diferença por fase chega a 0,19 pu (C_B, fase C de Ibiúna: 1,39 → 1,21); o maior pico muda no máximo 0,07 pu.
   A frase "sensibilidade ao modelo de até 0,1 pu nos picos" vale para os maiores picos. Para fases isoladas e para o circuito são durante a falta, escrever "até 0,12 pu" (0,19 numa fase isolada na abertura).
5. **Carga residual.** Depende bastante do modelo: até 0,30 pu (C_B, fase C: 1,27 com JMarti, 0,96 com Bergeron). O texto já aponta a deriva do JMarti. A faixa "1,2 a 1,8 pu" deve ganhar a ressalva "com Bergeron, 1,0 a 1,6 pu nos casos A, B e C".
6. **Interrupção da falta.** Com Bergeron, a fase A abre em 125,0–125,5 ms, ou seja, cerca de 105 ms após o início do curto, como nos casos JMarti.

### Mudanças adicionais no Word (substituem o item 9 da lista acima)

9. Seção 9: trocar "No corredor a 40 m, os ciclos distintos (B) reduzem a indução; no circuito duplo, a aumentam" por "No circuito duplo, os ciclos distintos dobram a indução (0,031 → 0,068 pu), resultado confirmado com o modelo Bergeron. No corredor a 40 m, a indução fica em cerca de 0,01 pu com as duas transposições; a diferença entre A e B com JMarti (0,019 × 0,009) vem do defeito desse modelo nas geometrias planas (Tabela 11)".
10. Tabela 11: preencher o Bergeron do circuito duplo (0,119 / 0,046 / 0,039).
11. Limitações: "Os casos B e C foram refeitos com Bergeron para medir a sensibilidade ao modelo. Os maiores picos mudam até 0,07 pu e a indução no circuito duplo não muda. Os picos do circuito são durante a falta mudam até 0,12 pu, e a carga residual até 0,3 pu."
12. Seção 10 (conclusão sobre C): apoiar "as fases sãs do circuito sem defeito sobem mais" na componente de 60 Hz (fase B 1,25–1,28 contra 1,11–1,13 pu no corredor), além do pico.
