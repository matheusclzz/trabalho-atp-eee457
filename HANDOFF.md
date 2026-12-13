# HANDOFF — Trabalhos ATP (EEE457 Transmissão de Energia Elétrica, UFRJ 2026/2)

> **Atualização de 12/12/2026 (noite):** o Trabalho 2 foi concluído e revisado. O relatório está em `ENVIO_Trabalho2/`. **Para o T2, leia `HANDOFF_T2.md`.** Este arquivo continua valendo para o T1 e, no T2, só para o ambiente (seção 3), as armadilhas do ATP (seção 5) e as regras (seção 8). As menções abaixo a "T2 não iniciado" ficaram desatualizadas.

Leia este arquivo inteiro antes de fazer qualquer coisa. Ele foi escrito para uma IA (ou pessoa) que não participou do trabalho e precisa continuar dele sem refazer nada.

Professor: Antonio Carlos Siqueira de Lima. GitHub da disciplina: `acslima/EEE457` (cópia local em `08_Github_da_disciplina/repo_EEE457`).

## 1. Situação em 12/12/2026

| Trabalho | Prazo (Classroom) | Estado |
|---|---|---|
| Trabalho 1 — Transitórios na LT 500 kV Ibiúna–Bateias | qua 16/12, 23:59 | **Simulado, validado e com relatório pronto.** Fase atual: caça a erros. |
| Trabalho 2 — Análise de desempenho de um circuito de 500 kV | sex 18/12, 23:59 | **Não iniciado.** O circuito do grupo ainda não foi definido. |

Relatório oficial do Trabalho 1: `11_Trabalho1_resolucao/Trabalho1_Transitorios_Ibiuna_Bateias.docx` (16 páginas; o Apêndice A traz a montagem do Caso A no ATPDraw). Existe também um rascunho no Claude Docs; ele é secundário e pode estar defasado. **O .docx é a fonte da verdade.** Falta pôr os nomes do grupo na capa.

## 2. Mapa das pastas

Pasta `Trabalho ATP` (este repositório):

| Pasta | Conteúdo |
|---|---|
| `00_LEIA-ME_Indice_e_Plano.md` | Índice do material do professor, enunciados consolidados, tabela de SIL dos circuitos de 500 kV, ambiguidades do Trabalho 2 |
| `01`–`10` | Material do professor em ordem cronológica de postagem (cada pasta tem `00_POSTAGEM.txt`). **Não alterar.** |
| `06_TRABALHO_1_Enunciado` | Enunciado do T1. Comentário do professor: "Para o circuito duplo use a configuração 500CDV4" |
| `07_Aula_01-12_...` | Arquivos da aula feitos pela colega Ana (stb65_1 a stb65_4) — base da rede |
| `08_Github_da_disciplina/repo_EEE457` | Cópia do GitHub do professor (nota EPE, tabelas de parâmetros, rotina de cálculo de parâmetros, CSV de impedâncias das barras para o T2) |
| `09_TRABALHO_2_Enunciado` | Enunciado do T2 + figura de exemplo do radar |
| `10_Exemplo_Energizacao_SSimao_Jaguara` | Exemplo do professor; usado para validar a cadeia de simulação |
| `11_Trabalho1_resolucao` | **Tudo do T1:** relatório .docx, `RESULTADOS.md` (diário completo), `comparativo.csv/.md`, `prof_params.csv`, uma subpasta por caso (`caso_A`, `caso_B`, `caso_C_A`, `caso_C_B`, `caso_A_berg`, `caso_D`) com .atp/.lis do pior caso, CSVs e figuras, `scripts/` |
| `11_.../VALIDACAO_relatorio.md` e `RESPOSTA_CLAUDE_CODE.md` | Troca entre o revisor (chat) e o executor (Claude Code): o que foi conferido, corrigido e por quê |
| `ATP_work_essencial/` | Cópia de `C:\ATP\work` sem as varreduras e sem os .pl4 (ver seção 4) |
| `CLAUDE.md` | Instruções antigas para o Claude Code (etapas 1–3). Este HANDOFF as substitui. |

Fora do Git (zip separado, ver seção 4): `ATP_work_completo.zip` = `C:\ATP\work` inteiro, com as 6×34 simulações de varredura e todos os .pl4 (≈ 1,3 GB descompactado).

## 3. Reconstruir o ambiente num PC novo (Windows)

1. Python 3.9+ com `numpy`, `scipy`, `matplotlib`, `pandas` (`pip install --user numpy scipy matplotlib pandas`).
2. Instalar o ATP **em `C:\ATP`** (os scripts usam esse caminho fixo; não use caminho com espaço ou acento):
   - extrair `01_.../ATPDraw78p4 (2).zip` → `C:\ATP\ATPDraw\` e `01_.../atpmingw_2024.zip` → `C:\ATP\solver\`;
   - PlotXY não vem no material: baixar `PlotXY-2026-Nov-Win.zip` em https://ceraolo-plotxy.ing.unipi.it/ e extrair em `C:\ATP\PlotXY\` (opcional: os scripts leem o .pl4 em Python);
   - criar a pasta vazia `C:\ATP\benchmarks_ATP\` (o script exige);
   - copiar `02_Script_instalacao_ATP\*` para `C:\ATP\` e rodar `python instalar_atp.py --simular`, depois `python instalar_atp.py --abrir-padroes`.
3. No ATPDraw: F10 (ATP Connection) → Solver = `C:\ATP\solver\tpgigm.exe`.
4. Copiar `ATP_work_essencial\` para `C:\ATP\work\` (ou extrair `ATP_work_completo.zip` em `C:\ATP\work\` para ter tudo, incluindo os .pl4).
5. Teste: `python 11_Trabalho1_resolucao/scripts/validar_ssimao_jaguara.py C:/ATP/work/validacao/STB65_energ_SSimao_Jaguara.pl4` (exige o .pl4 do zip completo; sem ele, gere o caso pelo ATPDraw com F2). Deve dar 2,26/2,20/2,16 e 2,57/1,93/2,16 pu.

## 4. Regenerar os resultados (sem gastar IA)

Todos os scripts estão em `11_Trabalho1_resolucao/scripts/` e escrevem em `C:\ATP\work\T1\` e em `11_Trabalho1_resolucao/caso_*`.

```
cd "Trabalho ATP/11_Trabalho1_resolucao/scripts"
python rodar_t1.py A B C_A C_B A_berg D        # ~1,5 min por caso (34 fechamentos + curto)
python comparar_casos.py A B C_A C_B A_berg D  # gera comparativo.csv/.md
python regerar_tabelas_II.py                   # só refaz os CSV do item II a partir dos .pl4 existentes
python prof_params.py                          # parâmetros pela rotina do professor -> prof_params.csv
```

`montar_caso_t1.py` parte de `C:\ATP\work\T1\ana\stb65_3.atp` e dos .pch em `C:\ATP\work\T1\lcc\` (ambos estão em `ATP_work_essencial`).

Solver pela linha de comando: definir `GNUDIR=C:\ATP\solver\` e rodar `tpgigm.exe both caso.atp s -R` (isso já está em `atp_run.py`).

## 5. Armadilhas já resolvidas (não perca tempo com elas)

1. `tpbigm` estoura a Lista 20 com a rede STB-65 completa → usar **`tpgigm`**.
2. Pela linha de comando o solver só acha o STARTUP com a variável **`GNUDIR`** (não basta `ATPDIR`). Pelo ATPDraw (F2) funciona normal.
3. O `stb65_4` da Ana está corrompido/incompleto: matriz Ti sobrescrita em 6 trechos, circuito 2 desligado, sem chave de falta. **Não usar**; a base é o `stb65_3`.
4. Nos arquivos da Ana os dois circuitos eram LCCs trifásicos separados (sem acoplamento). A LT 122–895 foi refeita com **4 LCCs de 6 fases** (55+110+110+55 km).
5. **JMarti falha no corredor 2×500CSH7** (geometria plana, modos quase degenerados): o circuito desligado aparece com ~1 pu. Caso D usa **Bergeron**; o Caso A foi rodado também com Bergeron (`A_berg`) para comparar D com A no mesmo modelo.
6. Com JMarti a carga residual do circuito desligado **deriva** após a abertura (artefato de baixa frequência). Carga residual = média de **140–160 ms**.
7. A tensão induzida após a abertura é a **amplitude de 60 Hz** por mínimos quadrados (constante + rampa + 60 Hz, 200–250 ms). A medida antiga "meia excursão pico a pico" estava errada (até 3× maior) e foi abandonada.
8. Rail: R = 0,0673 Ω/km (regra do professor: Rcc 20 °C do `condutores-caa.csv` corrigida para 50 °C). Convenção de para-raios e flecha = a do STB-65 do professor (1 OPGW + 1 EHS, flecha EPE, para-raios com 80%).

## 6. Premissas do T1 (o enunciado não fixa; estão declaradas no relatório)

- Energização do circuito 1 por Bateias (barra 895), Ibiúna aberto, circuito 2 em operação; 3 polos simultâneos; varredura de um ciclo (20,0–36,5 ms, passo 0,5 ms); vale o pior caso.
- Curto fase-terra franco na fase A do circuito 1, no meio (165 km), em 20 ms; ordem de abertura em 120 ms nos dois terminais; polos abrem no zero de corrente; falta mantida.
- Δt = 2 µs; 1 pu = 408 248 V (pico fase-terra de 500 kV).

## 7. Pendências e próximos passos

**T1 — caça a erros (em ordem de prioridade):**
0. **Revisão das simulações de 13/12 concluída:** ver `11_Trabalho1_resolucao/REVISAO_SIMULACOES_T1.md`. Os itens 1 a 3 abaixo foram feitos e estão OK.
1. Comparar o regime permanente do `repo_EEE457/sistema_teste/STB65/stb65.acp` (o "original" do professor, com as tensões de barra) com o caso base (stb65_2/3). Os dois têm os mesmos componentes, mas os ajustes JMarti diferem. **Ainda não foi feito.** Se as tensões de barra divergirem, é problema sério.
2. Conferir em cada `.atp` de `caso_*` que a falta e os disjuntores estão nos nós e instantes declarados.
3. Conferir à mão o Ferranti de regime (~1,2 pu no terminal aberto).
4. Opcional: energizar também por Ibiúna para medir a sensibilidade ao lado da manobra.
5. Seções antigas do `RESULTADOS.md` ainda citam a "CA induzida no fim" (há aviso no fim do arquivo).
6. Qualquer número alterado deve ser propagado para `comparativo.*` e para o .docx; registrar a mudança em `RESULTADOS.md`.

**T2:** ler `00_LEIA-ME_Indice_e_Plano.md` (seção Trabalho 2) e `09_TRABALHO_2_Enunciado`. Modelo = o do exemplo da pasta 10 (fonte + equivalente de Thévenin do CSV `repo_EEE457/sistema_teste/STB65_equivalentes/` + linha), critérios (a)–(f), energização pelos dois terminais, radar de maior área. Definir primeiro o circuito do grupo.

## 8. Regras de trabalho

- Não alterar o material do professor (pastas 01–10). Trabalhar em cópias em `C:\ATP\work`.
- Todo resultado novo vai para `11_Trabalho1_resolucao/` (ou `12_Trabalho2_resolucao/`) com o .atp, o .lis, o CSV e uma linha no `RESULTADOS.md` dizendo o que mudou e por quê.
- Um número só entra no relatório se estiver num CSV gerado por script.
- Revisão cruzada: quem executa escreve; quem revisa confere recalculando a partir dos .pl4 e registra em `VALIDACAO_*.md`.
