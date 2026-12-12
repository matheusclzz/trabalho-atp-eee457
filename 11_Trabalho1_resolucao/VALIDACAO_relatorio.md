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
