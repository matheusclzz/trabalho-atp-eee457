# Revisão das simulações do Trabalho 1 (Claude Code, 13/12/2026)

Escopo: as simulações (ATP, ATPDraw e scripts) e os números que vêm delas. O texto do relatório fica com a revisão do chat.

## Veredito

**As simulações estão corretas e coerentes entre si.**
- O enunciado é atendido: A (I e II), B (I e II), C refazendo A e B, D repetindo A, 500CDV4 no circuito duplo e 40 m entre eixos.
- Os 12 `.atp` usam a rede do professor sem alteração.
- O ATPDraw reproduz o script.
- Os números do relatório saem dos `.pl4`.

Há **uma frase a corrigir** no Apêndice A e **duas observações** que podem entrar como limitação.

## O que foi conferido

| # | Conferência | Como | Resultado |
|---|---|---|---|
| 1 | Enunciado × casos simulados | Leitura de `06_.../00_POSTAGEM.txt` e do comentário (500CDV4) | Tudo coberto (ver "Enunciado" abaixo) |
| 2 | Os 12 `.atp` dos casos | `scripts/auditar_atp_t1.py` → `auditoria_atp.md` | **12 de 12 OK** (detalhes abaixo) |
| 3 | Rede base × STB-65 postado pelo professor no Classroom | `.atp` gerado pelo ATPDraw a partir de `05_.../stb65_1.acp` | **Idêntica** fora da LT 122–895 |
| 4 | Rede base × STB-65 do GitHub do professor (`stb65.acp`) | idem, mais simulação do regime das 195 barras | Uma diferença de dado: fonte G0013 (UHE Machadinho, barra 915) com 10 543 V em vez de 11 098 V (−5%). Fora isso, só o ajuste JMarti (~0,05%) |
| 5 | Efeito dessa diferença nos nossos resultados | Caso A, itens I e II, rodados de novo com a G0013 do GitHub | Picos até **0,008 pu** menores; nenhuma conclusão muda |
| 6 | ATPDraw × script (caso A) | `validacao_atpdraw_I/II.csv` | Picos com diferença máxima de **0,0004 pu** |
| 7 | ATPDraw × script, regime de toda a rede | `scripts/comparar_regime_atpdraw.py` | 195 barras: mediana 0,008%, máximo 0,26% e 0,15° (ver achado 1) |
| 8 | Ferranti (terminal aberto em regime) × fórmula 1/cos(βl) | `.pl4` de 75–100 ms × parâmetros de sequência positiva | A: 1,094–1,100 contra **1,096**; C: 1,103–1,108 contra 1,099; D: 1,096–1,105 contra 1,098. Diferença abaixo de 1% |
| 9 | Números do relatório × `.pl4` | `scripts/recalcular_numeros_t1.py` (código independente) → `recalculo_numeros.csv` | 72 grandezas (6 casos × 12): diferença máxima de **0,0005 pu**, que é arredondamento |
| 10 | Tabelas do .docx × `comparativo.csv` | Extração das 14 tabelas do .docx | Tabelas 7–10, 12 e 13: **todas batem** com 2 casas. Tabelas 3 e 4 batem com os dados do modelo |
| 11 | Parâmetros (Tabela 4) e "x0m do duplo ≈ dobro do corredor" | Saídas do ATP LINE CONSTANTS | 0,784 contra 0,416 Ω/km (razão 1,88): a frase está correta |

### Detalhes da auditoria dos `.atp` (item 2)
- Em todos os casos:
  - dT = 2 µs;
  - 4 trechos de 6 fases. O bloco de cada trecho é igual ao `.pch` de 55/110/110/55 km da geometria do caso;
  - restante da rede igual ao `stb65_3` da Ana, linha a linha. Só mudam o Tmax e o IPLOT, de propósito.
- Transposição lida dos nós (fase da rede em cada condutor), trechos a→d a partir de Ibiúna:
  - A e D: C1 e C2 ABC/BCA/CAB/ABC;
  - B: C2 ABC/CAB/BCA/ABC;
  - C_A: C2 CBA/ACB/BAC/CBA;
  - C_B: C2 CBA/BAC/ACB/CBA.

  Todas iguais à Tabela 2 do relatório.
- Item I: disjuntor B0895→X0044 fecha os 3 polos em 30 ms (pior caso), Tmax 100 ms.
- Item II:
  - disjuntores B0122–VFIM e B0895–X0044 fechados desde o regime, com ordem de abertura em 120 ms;
  - curto C1J2A–terra em 20 ms, no meio da LT (165 km);
  - Tmax 250 ms.
  - No caso A, os polos abrem de 122,5 a 129,4 ms (zero de corrente); a fase em falta abre por volta de 124,6 ms. O curto dura cerca de 105 ms, coerente com "interrompido em 100 ms" (Tabela 6 do relatório).

## Achados

### 1. Corrigir uma frase do Apêndice A (o texto é meu)
- **Frase atual:** "A rede é fisicamente a mesma; só os rótulos mudam."
- **Por que está errada:** a renomeação de fases do ATPDraw é consistente para fontes, transformadores e cargas. Nas linhas transpostas da rede, porém, ela gira a posição física das fases na torre. Isso atinge 93 trechos de 31 linhas, todas longe da LT 122–895, e muda o regime em até 0,26% em barras distantes (370, 535, 536). Nos picos da LT estudada a diferença é de 0,0004 pu.
- **Texto proposto:** "A renomeação é consistente em fontes, transformadores e cargas. Nas demais linhas transpostas da rede, ela equivale a girar a posição das fases na torre, o que altera o regime em no máximo 0,3% em barras distantes; nos picos da LT 122–895 a diferença é de 0,0004 pu (Tabela A1)."
- No `RESULTADOS.md` já corrigi.

### 2. Versão do STB-65 (opcional, como limitação)
- Usamos a versão postada no Classroom, que é a mesma dos arquivos de sala.
- A do GitHub, que o professor chama de "arquivo original", difere só na fonte de Machadinho (−5%).
- Efeito nos nossos picos: no máximo 0,008 pu.
- **Sugestão de frase:** "A rede usada é a do Classroom (stb65_1); a versão do GitHub difere apenas na tensão interna da UHE Machadinho (−5%), o que reduziria os picos em no máximo 0,008 pu."

### 3. Circuito sem defeito em regime (opcional)
O relatório mostra os picos do circuito 2 durante a falta. Se o chat quiser cobrir também o "regime", a amplitude de 60 Hz no meio do circuito 2 está em `c2_regime_60hz.csv`:

| Caso | Durante a falta, 80–120 ms (A / B / C) | Após a abertura, 200–250 ms (A / B / C) |
|---|---|---|
| A | 0,48 / 1,13 / 1,26 | 1,03 / 1,03 / 1,03 |
| B | 0,48 / 1,12 / 1,26 | 1,03 / 1,03 / 1,03 |
| C (transp. A) | 0,37 / 1,28 / 1,33 | 1,03 / 1,05 / 1,04 |
| C (transp. B) | 0,37 / 1,25 / 1,34 | 1,04 / 1,03 / 1,05 |
| A-Bergeron | 0,48 / 1,12 / 1,26 | 1,03 / 1,03 / 1,03 |
| D | 0,42 / 1,21 / 1,34 | 1,05 / 1,07 / 1,06 |

### 4. Corrigido nesta revisão
- O `prof_params.csv` mostrava as mútuas de sequência zero com escala errada: ×1000 em r0m/x0m e ×1000 a mais em b0m. Por exemplo, CDV4 x0m aparecia como 1026 e o certo é 1,026 Ω/km.
- Corrigi o script e regenerei o CSV.
- O relatório não usava esses valores, então nada muda nele.

## Pendências do HANDOFF
1. Comparar com o STB-65 original do professor: **feito** (itens 3 a 5).
2. Conferir chaves e instantes nos `.atp`: **feito** (item 2).
3. Conferir o Ferranti à mão: **feito** (item 8).
4. Energizar também por Ibiúna: **não feito**. É opcional; o relatório já declara essa limitação.
5. Seções antigas do `RESULTADOS.md` com "CA induzida no fim": continuam marcadas com aviso.

## Mensagem para colar no chat

> Revisão das simulações do T1 feita pelo Claude Code (detalhes em 11_Trabalho1_resolucao/REVISAO_SIMULACOES_T1.md). Resultado:
> - Os 12 .atp foram auditados.
> - Os 72 números do comparativo foram recalculados dos .pl4 por código independente (dif. ≤ 0,0005 pu), e as Tabelas 7–10, 12 e 13 do .docx batem com eles.
> - O ATPDraw reproduz o script (0,0004 pu).
> - O Ferranti bate com 1/cos(βl) (< 1%).
> - A rede é idêntica ao stb65_1 do Classroom.
>
> Pontos para o texto:
> (1) Apêndice A: trocar "A rede é fisicamente a mesma; só os rótulos mudam." por "A renomeação é consistente em fontes, transformadores e cargas. Nas demais linhas transpostas da rede, ela equivale a girar a posição das fases na torre, o que altera o regime em no máximo 0,3% em barras distantes; nos picos da LT 122–895 a diferença é de 0,0004 pu (Tabela A1)."
> (2) Opcional, em limitações: a versão do STB-65 no GitHub difere só na fonte de Machadinho (−5%); o efeito nos picos é de no máximo 0,008 pu.
> (3) Opcional: amplitudes de 60 Hz do circuito são durante a falta e após a abertura estão em c2_regime_60hz.csv, se quiserem cobrir "transitório e regime".

## Arquivos desta revisão
- **Scripts:** `scripts/auditar_atp_t1.py`, `scripts/comparar_regime_atpdraw.py`, `scripts/recalcular_numeros_t1.py`.
- **Resultados:** `auditoria_atp.md`, `recalculo_numeros.csv`, `c2_regime_60hz.csv`.
- **Arquivos do professor:** `.atp` gerados a partir dos dois STB-65 em `C:\ATP\work\T1\prof\`.
- **Sensibilidade à G0013:** `C:\ATP\work\T1\sens_G0013\`.
