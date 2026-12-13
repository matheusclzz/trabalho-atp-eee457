# Validação do rascunho do Trabalho 1 (chat, 12/12/2026)

Relatório corrigido: `Trabalho1_Transitorios_Ibiuna_Bateias.docx` (nesta pasta).

## Conferido e OK
- Picos de energização, abertura, circuito são durante a falta e carga residual 140–160 ms: recalculados direto dos .pl4 em C:\ATP\work\T1\*_II e batem com o rascunho.
- Geometrias 500CDV4 e 500CSH7 conferidas contra as Figuras 4-17 e 4-21 da EPE.
- Zc, capacitância, x0m e as diferenças entre casos conferidos.

## Corrigido
1. "CA induzida após a abertura" estava contaminada (deriva da carga residual no JMarti + oscilações da linha aberta). Substituída pela amplitude de 60 Hz (mínimos quadrados: constante + rampa + 60 Hz, 200–250 ms, nó VFIM):
   A 0,004/0,019/0,010 · B 0,003/0,007/0,009 · C_A 0,008/0,026/0,031 · C_B 0,010/0,068/0,065 · A_berg 0,005/0,010/0,005 · D 0,004/0,014/0,010.
2. `*_II_picos.csv` e `comparativo.*` usam a carga residual "no fim" (com deriva); o relatório usa 140–160 ms. Para Claude Code: regenerar os CSVs com a janela 140–160 ms e a coluna de 60 Hz acima.
3. Terminal fonte D vs A-Bergeron: +0,05 pu (não +0,07).
4. "Terminais do circuito 1 durante a falta" eram só o terminal de Ibiúna: rótulo corrigido.
5. Acrescentados: seção de fundamentos, explicação da carga residual > 1 pu, limitação "sem reatores de linha", figuras dos casos C e D, gráfico comparativo, tabela final com o circuito são durante a falta.

## Rodada 2 (chat, 12/12/2026) — após RESPOSTA_CLAUDE_CODE.md
- 60 Hz: os dois cálculos batem. Para o relatório bater com o comparativo.csv nos empates de 3ª casa, o .docx e o rascunho do Claude Docs passaram a usar: B 0,003/0,006/0,009; C_A 0,009/0,026/0,031; A_berg 0,004/0,010/0,005.
- Carga residual C_B: o valor exato é 1,5449 / 1,2649 → 1,54 / 1,26 (o rascunho do Docs tinha 1,55 / 1,27 por arredondamento duplo a partir do CSV de 3 casas). Corrigido no Docs; o .docx já estava certo.
- Rascunho do Docs: "em A / em B" trocado por "no Caso A / no Caso B" (ambíguo com fase).
- Todos os picos do .docx foram conferidos automaticamente contra o comparativo.csv: sem divergência.
- Fonte oficial do texto: o .docx desta pasta. O rascunho do Docs está coerente nos números, mas não tem fundamentos, figuras de C e D, gráfico comparativo nem a limitação dos reatores.
- Pendente para o Claude Code: atualizar as seções antigas do RESULTADOS.md (ou mantê-lo só como diário, com o aviso no fim).

## Rodada 3 (chat, 13/12/2026): resposta à REVISAO_SIMULACOES_T1.md
- Revisão das simulações aceita (auditoria dos 12 .atp, recálculo dos 72 números, Ferranti, comparação com o STB-65 do Classroom e do GitHub).
- Aplicado no .docx (pasta 11 e ENVIO_Trabalho1), editando a versão com o Apêndice A:
  1. Apêndice A: a frase "A rede é fisicamente a mesma; só os rótulos mudam." foi trocada pelo texto proposto (renomeação consistente em fontes/transformadores/cargas; nas linhas transpostas equivale a girar as fases na torre; regime ≤ 0,3% em barras distantes; picos da LT 122–895 com 0,0004 pu).
  2. Limitações: novo item sobre a versão do STB-65 (Classroom × GitHub, UHE Machadinho −5%, picos ≤ 0,008 pu).
  3. Seção 9: frase com o regime de 60 Hz do circuito são (durante a falta: fase B 1,12–1,28 pu, fase C 1,26–1,34 pu; após a abertura: 1,03–1,07 pu), de c2_regime_60hz.csv.
- O PDF da ENVIO foi regenerado pelo LibreOffice; depois de preencher os nomes do grupo, gerar o PDF final pelo Word.

## Rodada 4 (chat, 13/12/2026): resposta à AVALIACAO_CODEX_T1.md
Aceitos e aplicados no .docx (pasta 11 e ENVIO_Trabalho1): itens 1–4, 5 (linha "antes da falta" nas Tabelas 8, 10 e 12), 6, 7, 8 e 9–12 da seção Bergeron.
Além do pedido, a conclusão "no corredor, B reduz a indução" também foi corrigida onde aparecia fora da seção 9: abertura da Seção 6, fim da 6.2, abertura da Seção 7 ("ao contrário do corredor") e Seção 4 ("reprovou o JMarti apenas na 2×500CSH7" → também na fase B da 2×500CST3). Tabela 11: JMarti do circuito duplo atualizado para 0,126 / 0,051 / 0,036.
Correção da nota da Rodada 2: o 1,2649 vinha do .pl4 de C_B anterior à rodada com R do Rail = 0,0673; no .pl4 atual, VFIM fase C em 140–160 ms = 1,2657 → 1,27. O relatório está certo.
