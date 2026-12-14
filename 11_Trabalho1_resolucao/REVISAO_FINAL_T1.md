# Revisão final do Trabalho 1 — Claude Code, 13/12/2026 (noite)

Nada foi remontado nem rodado de novo. As conferências usam os arquivos que já existiam.

## 1. Circuitos do ATPDraw (Caso A, itens I e II)

- Os `.acp` da pasta de entrega (`ENVIO_Trabalho1/Anexo_simulacoes_ATP/atpdraw_caso_A/`) são idênticos, byte a byte, aos projetos de trabalho (`C:\ATP\work\T1\atpdraw\T1_casoA.acp` e `T1_casoA_II.acp`).
- Abri cópias dos dois no ATPDraw 7.8 e usei ATP > Sub-process > Make ATP file.
- O `.atp` gerado agora é **idêntico** ao que foi simulado. As únicas diferenças são duas linhas de caminho:
  - o comentário "from project";
  - a pasta do `$INSERT` do arquivo `s65_02163.pch`, cujo conteúdo também é idêntico.
- Ajustes conferidos na tela: item I com dT 2E-6 e Tmax 0,1 s; item II com Tmax 0,25 s e 60 Hz.
- Esse `.atp` já tinha sido validado contra o script: diferença de pico de no máximo 0,0004 pu (Tabela A1), mesma ligação dos trechos, mesmos tempos de chave e curto na fase certa.
- Conclusão: os projetos entregues reproduzem exatamente as simulações do Apêndice A.

## 2. Arquivos de entrada de todas as simulações (`auditoria_atp.md`)

- Auditoria refeita nas 18 simulações: A, B, C_A, C_B, A_berg e D, mais B_berg, C_A_berg e C_B_berg, cada uma nos itens I e II. **18/18 OK.**
- Em cada uma conferi:
  - passo de tempo e tempo total;
  - os 4 trechos de 6 fases, iguais aos modelos de linha calculados;
  - a sequência de fases de cada caso;
  - os tempos das chaves;
  - o restante da rede, igual ao stb65_3 da Ana.

## 3. Anexo de envio

- Os 54 arquivos de `ENVIO_Trabalho1/Anexo_simulacoes_ATP/` são idênticos aos simulados em `C:\ATP\work` e às tabelas da pasta 11.

## 4. Números

- Os 72 valores do `comparativo.csv` foram recalculados dos `.pl4` por outro caminho: diferença máxima 0,0005 (arredondamento).
- Os **252 números** das Tabelas 7, 8, 9, 10, 12 e 13 do Word foram conferidos contra os `.pl4`, com precisão total (`scripts/conferir_tabelas_docx.py`, saída em `conferencia_tabelas_docx.txt`):
  - **241 batem exatamente**;
  - **11** diferem por arredondamento duplo (o valor exato foi arredondado primeiro para 3 casas e depois para 2). Diferença de no máximo 0,005 pu, sem efeito em nenhuma conclusão.
- Lista dos 11, caso se queira o arredondamento estrito:

| Tabela | Caso | Grandeza, fase | Word | Valor exato | Arredondamento estrito |
|---|---|---|---|---|---|
| 7 | A | terminal aberto, pior caso, C | 1,86 | 1,8548 | 1,85 |
| 7 | B | terminal aberto, média, C | 1,64 | 1,6348 | 1,63 |
| 8 | A | meio do circuito 2 na abertura, C | 1,27 | 1,2649 | 1,26 |
| 8 | B | 60 Hz induzida, B | 0,006 | 0,00653 | 0,007 |
| 10 | C transp. A | Bateias na abertura, A | 0,59 | 0,5845 | 0,58 |
| 10 | C transp. A | 60 Hz induzida, A | 0,009 | 0,00849 | 0,008 |
| 12 | A-Bergeron | induzida antes do fechamento, A | 0,007 | 0,00753 | 0,008 |
| 12 | D | induzida antes do fechamento, A | 0,009 | 0,00846 | 0,008 |
| 12 | A-Bergeron | meio do circuito 2 antes da falta, B | 1,08 | 1,0748 | 1,07 |
| 12 | A-Bergeron | meio do circuito 2 durante a falta, C | 1,37 | 1,3645 | 1,36 |
| 12 | A-Bergeron | 60 Hz induzida, A | 0,004 | 0,00454 | 0,005 |

- A Tabela 11 (teste de 55 km) confere com os testes isolados.
- A Tabela A1 confere com `validacao_atpdraw_*.csv`.

## Resultado

Os circuitos do ATPDraw, os arquivos de entrada, o anexo e os números do relatório estão corretos.
O único ajuste possível é cosmético: os 11 arredondamentos acima.

## Revisão contra o enunciado (14/12/2026)

Enunciado atendido em todos os itens: A-I, A-II, B-I, B-II, C (transposições de A e de B, itens I e II, 500CDV4) e D (6 subcondutores, LPNE, itens I e II).
Números só do texto, conferidos nos .pl4/.lis: polos abrem em 122,1–130,1 ms; fase em falta em 124,3–125,5 ms;
varredura A 1,34–1,89; C1 meio na falta (A) 1,36–1,38; 60 Hz do C2 na falta B 1,11–1,28 e C 1,26–1,34; C2 após abertura 1,03–1,07;
D − A-Bergeron +0,11/+0,05/+0,21/+0,34; sensibilidade Bergeron 0,07/0,12/0,19/0,3; Mvar, Zc, SIL e % da Tabela 4; Figura 6; PDF = docx.

Pendências encontradas:
1. Capa com "[nome 1], [nome 2], [nome 3]".
2. Seção 11 e Apêndice A citam a pasta 11_Trabalho1_resolucao (com .lis e scripts) e as subpastas atpdraw/figuras_atpdraw, que o professor não recebe;
   a entrega tem Anexo_simulacoes_ATP (só .atp, .acp e CSV). A lista de subpastas também omite caso_B_berg, caso_C_A_berg e caso_C_B_berg.
3. Seção 3.1 e Tabela 6 dizem JMarti e "iguais em todos os casos" sem ressalvar que D (e as rodadas de sensibilidade) usam Bergeron.
4. Seção 8.2: "o Bergeron ... dá picos um pouco maiores" vale para energização e falta; na abertura e na carga residual o Bergeron dá valores menores (até −0,07 e −0,3 pu).
5. Conclusões: "no máximo 0,05 pu" entre transposições; no Caso C a abertura difere 0,055 pu e a carga residual 0,08 pu.
6. (Opcional) 11 arredondamentos duplos da seção anterior; figuras A0/A1b/A2b ainda fora do Word.
