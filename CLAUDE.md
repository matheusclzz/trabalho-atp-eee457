> **Trabalho 2 (12/12/2026): leia `CLAUDE_T2.md` — instruções completas do T2 (LT Poços de Caldas–Itajubá), incluindo a regra de consultar o GitHub do professor a cada sessão.**

> **Atualização 12/12/2026: leia primeiro `HANDOFF.md`.** Ele descreve o estado atual e substitui as etapas abaixo, que ficam só como histórico.

# Contexto para o Claude Code — Trabalho ATP (EEE457, UFRJ)

Aluno: Matheus. Disciplina: Transmissão de Energia Elétrica 2026/2, Prof. Antonio Carlos S. de Lima.
Esta pasta é compartilhada com um chat do Claude (claude.ai), que organizou o material e faz planejamento e análise.
Leia primeiro `00_LEIA-ME_Indice_e_Plano.md`: tem o índice das pastas, os enunciados consolidados e os prazos.

## Prioridade: Trabalho 1 (entrega quarta 16/12, 23:59)

O enunciado está em `06_TRABALHO_1_Enunciado/00_POSTAGEM.txt`. O ponto de partida são os arquivos da aula feitos pela Ana, em `07_Aula_01-12_arquivos_da_Ana_Trabalho1_feito_em_sala/` (stb65_1 → stb65_4).
O Trabalho 2 (entrega 18/12) fica para depois. O circuito dele ainda não foi definido.

## Regras

- Não alterar os arquivos originais das pastas 01–10. Trabalhe em cópias.
- O ATP não aceita espaços nem acentos no caminho. Instale em `C:\ATP` e rode as simulações em `C:\ATP\work\T1\`.
- Resultados que o Matheus e o chat precisam ver vão para `11_Trabalho1_resolucao/` (crie a pasta se não existir): `.atp` usados, `.lis`, CSVs de picos, figuras PNG e um `RESULTADOS.md` com o que foi rodado e os números. Os `.pl4` grandes podem ficar só em `C:\ATP\work`.
- Base de tensão: 1 pu = 408 248 V de pico fase-terra (500 kV).

## Etapa 1 — Instalação (Windows, Python já instalado)

1. Extraia para `C:\ATP\_pacote\`:
   - `01_Instalacao_ATP_programas_e_manual/ATPDraw78p4 (2).zip` → `ATPDraw/` (versão mais nova; a p1 é fallback);
   - `atpmingw_2024.zip` → `solver/` (tpbigm.exe, tpgigm.exe, startup);
   - os scripts de `02_Script_instalacao_ATP/`.
2. O `instalar_atp.py` exige `PlotXY/PlotXY.exe` e `benchmarks_ATP/`, que não vieram no material. Opções, em ordem:
   - (a) baixar o PlotXY oficial (site do PlotXY / EEUG) se a rede permitir;
   - (b) senão, criar as pastas e um placeholder, informar o Matheus e usar o plot embutido do ATPDraw 7.8 + leitura do .pl4 em Python.

   Não editar o script do professor. Se for preciso, contorne criando a estrutura.
3. `python instalar_atp.py --simular`, depois `python instalar_atp.py --abrir-padroes`. Conferir em ATPDraw: ATP > ATP Connection (F10).
4. Confirmar que `STARTUP` tem NOPISA = 0 (PlotXY lê o .pl4).

## Etapa 2 — Validação da cadeia

Abra `10_Exemplo_Energizacao_SSimao_Jaguara/STB65_energ_SSimao_Jaguara.acp` no ATPDraw e gere o .atp (o Matheus faz na GUI se necessário; F2 roda). Rodar o .atp pela linha de comando com `tpbigm.exe` e ler os picos.
Esperado (PDF da mesma pasta): Caso A, terminal aberto JAABR ≈ 2,26 / 2,20 / 2,16 pu. Caso B, SSABR ≈ 2,57 / 1,93 / 2,16 pu.
Escrever em Python: leitor de .pl4 (há pacotes prontos, ex. `readPL4`; ou parser próprio) + extração de picos por nó + gráficos.
Se não bater, parar e relatar antes de seguir.

## Etapa 3 — Trabalho 1 (casos)

Linha Ibiúna (122) – Bateias (895), 330 km, 500 kV, rede STB-65 completa (arquivos da Ana).
Os dois circuitos ficam no mesmo corredor com 40 m entre eixos. Precisam estar num LCC de 6 fases para haver acoplamento mútuo.
Transposição em 1/6–1/3–1/3–1/6 como no exemplo, com objetos TRANSP entre trechos.

| Caso | Geometria | Transposição | I: energizar 2º circuito com 1º em operação | II: curto no meio, abertura em 100 ms |
|---|---|---|---|---|
| A | 2× 500CST3 (4×Gannet), eixos a ±20 m | mesmo sentido | sim | sim |
| B | idem | ciclos distintos (ex.: C1 ABC→BCA→CAB, C2 ABC→CAB→BCA) | sim | sim |
| C | circuito duplo 500CDV4 | A e B | sim | sim |
| D | 2× LPNE 6 subcondutores (ex. 500CSH7 6×Rail), 40 m | como A | sim | sim |

Geometrias e parâmetros: `08_Github_da_disciplina/repo_EEE457/data/EPE-DEE-NT-012-2018-rev1.pdf` (figuras das torres) e `repo_EEE457/Transmission_Line_Parameters_All_26_Tables/*.csv` (para conferir z1, y1).

Saídas por caso:
- I: picos de tensão no terminal aberto e no terminal fonte, por fase.
- II: tensões nos terminais da linha em falta durante a abertura dos disjuntores e tensões induzidas no circuito são (transitório e regime).
- Tabela comparativa A × B × C × D.

Antes de rodar em lote, primeiro inspecione no ATPDraw (com o Matheus) como a Ana modelou os dois circuitos em stb65_2/3/4 e documente em `11_Trabalho1_resolucao/RESULTADOS.md`: se são LCCs separados ou um LCC de 6 fases, onde estão o disjuntor e o curto, e os instantes.
