# Trabalho 1: registro de execução

## Etapa 1: instalação do ATP (11/12/2026)

- Instalado em `C:\ATP` com o `instalar_atp.py` do professor, sem alterações no script (8/8 testes do `test_instalar_atp.py` passaram).
  - `C:\ATP\ATPDraw`: ATPDraw 7.8p4.
  - `C:\ATP\solver`: atpmingw 2024 (`tpbigm.exe`, que é o padrão do script). O `startup` é igual ao `startup.big` e tem **NOPISA = 0**.
  - `C:\ATP\_pacote\zips_extraidos`: extração bruta dos ZIPs, guardada como referência.
- O script recusa uma origem dentro do destino, então não dava para usar `C:\ATP\_pacote` como origem. As quatro pastas foram montadas direto em `C:\ATP` e o script rodou no modo "configurar instalação existente", que está previsto no `INSTALACAO.md`.
- **PlotXY:** não veio no material. Baixei a versão oficial `PlotXY-2026-Nov-Win.zip` (22 505 388 bytes) do site do autor, https://ceraolo-plotxy.ing.unipi.it/ (M. Ceraolo, Univ. Pisa), e instalei em `C:\ATP\PlotXY\`.
  - SHA-256 do ZIP: `aaff9189aaada2796baddf30dc40f7a738415ecbca1123aa33d7f6b73b103152`
  - SHA-256 do `PlotXY.exe`: `89c6f2ee47adb2a0ae8cdab78a437622fe6ea2ce7572acc7a21f08c85745ed6e`
  - Verificação: o Windows Defender não encontrou ameaças. O executável não tem assinatura digital. Na checagem estática, as importações são compatíveis com um app Qt, e não há APIs de download nem de injeção de processo. Os PDFs do ZIP são idênticos em tamanho aos do GitHub do autor.
  - O ZIP original e a extração ficaram em `C:\ATP\_pacote\plotxy_download\`.
- `benchmarks_ATP\` continua como placeholder: a pasta vazia existe só para o `instalar_atp.py`.
- O `ATPDraw.ini` foi gravado em `%APPDATA%\ATPDraw\` e a extensão `.acp` foi associada em HKCU.

### Solver pela linha de comando
- O `tpbigm.exe` desta versão **só encontra o STARTUP com a variável `GNUDIR=C:\ATP\solver\`**. Só com `ATPDIR` ele para com o erro "STARTUP ... failed".
- Atalho: `C:\ATP\work\rodar_atp.bat caso.atp`, executado dentro da pasta do caso.
- Para o `.pl4` ser gravado, o 2º cartão de controle precisa de ICAT = 1 (8º campo). O ATPDraw já gera assim.
- Teste: `C:\ATP\work\T1\_teste\teste.atp`, com fonte de 1 pu (408 248 V) sobre um RL de 10 Ω + 100 mH. Pico de 408 248 V e corrente de pico de 10 467 A, que bate com 408248/|10+j37,7| = 10 467 A. O `.pl4` saiu em formato PISA.

## Etapa 2: validação da cadeia com o exemplo S. Simão–Jaguara (12/12/2026)

**Resultado: OK.** Os picos nos terminais abertos batem com o PDF do professor.

### Como foi rodado
- O `.acp` da pasta 10 foi copiado para `C:\ATP\work\validacao\` e aberto no ATPDraw. O F2 gerou e rodou o caso. **O F2 do ATPDraw funciona** com a configuração "Same as Solver": o problema do `GNUDIR` só aparece ao rodar o solver pela linha de comando.
- O ATPDraw grava `.atp`, `.lis`, `.pl4` e `.pch` (um por trecho de LCC) em `C:\ATP\ATPDraw\ATP\`, porque o resultado não fica na pasta do projeto (`ResInPrj=Off`).
- Um único `.atp` contém os dois casos, montados como circuitos independentes: dT = 2 µs, Tmax = 60 ms, gravação no `.pl4` a cada 5 passos e fechamento simultâneo das três fases em t = 16,67 ms.
  - Caso A: fecha em S. Simão (SSIM→SSLT), com o terminal aberto em JAABR.
  - Caso B: fecha em Jaguara (JAGU→JALT), com o terminal aberto em SSABR.
- O `.lis` não lista os extremos, então os picos foram tirados do `.pl4` com `scripts/pl4.py`. Esse é o leitor próprio do formato PISA. Ele foi conferido no caso de teste RL, em que reproduz exatamente 408 248 V e 10 467,13 A.
- Script: `python scripts/validar_ssimao_jaguara.py C:/ATP/work/validacao/STB65_energ_SSimao_Jaguara.pl4`.
- Saídas: `validacao_SSimao_Jaguara/`, com `picos_validacao.csv`, `caso_A_tensoes.png`, `caso_B_tensoes.png` e o `.atp` e o `.lis` usados.

### Picos (|v| máximo, 1 pu = 408 248 V)

| Caso | Terminal | Fase A | Fase B | Fase C | Referência (PDF) |
|---|---|---|---|---|---|
| A (energiza por S. Simão) | aberto JAABR | **2,262** | **2,202** | **2,156** | 2,26 / 2,20 / 2,16 |
| A | fonte SSIM | 1,314 | 1,432 | 1,402 | — |
| B (energiza por Jaguara) | aberto SSABR | **2,568** | **1,932** | **2,160** | 2,57 / 1,93 / 2,16 |
| B | fonte JAGU | 1,768 | 1,579 | 1,523 | — |

### Dependências Python
- `numpy` e `matplotlib`, instalados com `pip install --user`.

## Etapa 3 (início): rodando os arquivos da Ana (12/12/2026)

As cópias estão em `C:\ATP\work\T1\ana\`, e os originais da pasta 07 não foram alterados. O ATPDraw gerou os três `.atp` com F2.

### Problema 1: com `tpbigm`, os três param com "Storage exceeded for EMTP List Number 20"
- A Lista 20 (LFSEM) guarda os dados das linhas JMarti. A rede STB-65 completa tem cerca de 58 trechos JMarti, e o `tpbigm` só aceita 100 000 posições nessa lista.
- **Solução:** usar o `tpgigm.exe`, do mesmo pacote, que aceita 2 000 000. Com ele, `stb65_2` e `stb65_3` rodam em cerca de 9 s. Pela linha de comando: `GNUDIR=C:\ATP\solver\` e `tpgigm.exe both caso.atp s -R`.
- No ATPDraw: em F10, trocar o Solver para `C:\ATP\solver\tpgigm.exe`.

### Problema 2: `stb65_4` para com KILL = 780 (erro de leitura em INDIST)
- Em 6 trechos JMarti da LT 122→895, o ATPDraw escreveu nomes de nós sobre o 1º número da 1ª linha da matriz de transformação Ti. A linha correta é `0.59251610  0.74956202 -0.32788844`, e a errada saiu como `B0895CX0046C0.74956202 -0.32788844`.
- O resto da matriz é idêntico ao do `stb65_2`, onde essa linha está intacta. Os nomes sobrescritos (X0046, X0049, X0052, X0054) não existem em nenhum outro ponto do `stb65_4`; são restos sem uso.
- **Correção:** `stb65_4_corrigido.atp`, com só essas 6 linhas trocadas. Ele roda com `tpgigm`.
- Ao regenerar pelo ATPDraw, o problema deve voltar. Para corrigir na origem, é preciso abrir os LCCs desses trechos no ATPDraw e salvar de novo, o que ainda vai ser investigado.

### Modelagem da LT Ibiúna (B0122)–Bateias (B0895) nos arquivos da Ana
Fonte: `.atp` gerados pelo ATPDraw e lidos com `scripts/inspecionar_lt_ibiuna_bateias.py`, mais os `.pl4` simulados com `tpgigm`.

**Comum aos três arquivos**
- Controle: dT = 2 µs, Tmax = 100 ms, saída no `.pl4` a cada 11 passos (22 µs). Regime inicial por fasores, com fontes a partir de t = −1. Saem 195 tensões de barra.
- Cada circuito é modelado como **LCCs trifásicos separados**, do tipo JMarti não transposto. **Não há LCC de 6 fases, então não há acoplamento mútuo entre os dois circuitos.**
- Geometria de cada LCC (configuração E3, tabela EPE 4-22):
  - 3 fases com 4 subcondutores em quadrado de 45,7 cm;
  - fases laterais em x = ±7,5 m, com altura de 32,2 m na torre e 12,7 m no meio do vão;
  - fase central em x = 0, mais alta, com 39,7 m na torre e 20,2 m no meio do vão;
  - 2 para-raios em x = ±6,2 m, com 44,25 m na torre e 28,6 m no meio do vão.
- Transposição por troca de ligação de fases entre trechos de 55 + 110 + 110 + 55 km (1/6–1/3–1/3–1/6), sem objeto TRANSP:
  - trecho 1: posições 1/2/3 = A/B/C;
  - trecho 2: B/C/A;
  - trecho 3: C/A/B;
  - trecho 4: volta para A/B/C.
  
  Os dois circuitos têm o mesmo ciclo e o mesmo sentido.

**stb65_2: LT reorganizada, caso base sem manobra**
- Circuito 1: B0122→X0044→X0045→X0046→B0895. Circuito 2: B0122→X0047→X0048→X0049→B0895. Não há chaves.
- Regime: B0122 ≈ 1,05 pu e B0895 ≈ 1,05 pu (pico fase-terra).

**stb65_3: energização do circuito 1 por Bateias, com o circuito 2 em operação**
- Circuito 1: VFIM→X0045→X0046→X0047→X0044. **VFIM é o terminal de Ibiúna, deixado em aberto.**
- Disjuntor: B0895 → X0044, nas 3 fases, fechando em **t = 1 ms**, simultâneo e sem dispersão, com abertura em 1000 s, ou seja, nunca abre.
- Circuito 2: B0122→X0048→X0049→X0050→B0895, em serviço.
- Resultado com `tpgigm`:

| Nó | Fase A | Fase B | Fase C |
|---|---|---|---|
| terminal aberto VFIM | 1,72 pu | 1,43 pu | 1,72 pu |
| terminal fonte B0895 | 1,09 pu | 1,19 pu | 1,16 pu |

  Os picos ocorrem entre 2 e 6 ms. A amostragem é de 22 µs, então os picos podem estar levemente subestimados.

**stb65_4: deveria ter o curto no meio da LT, mas está incompleto**
- Há um circuito com 6 trechos de 55 km: B0895 –(disjuntor, fecha em 1 ms)→ X0055→X0047→X0048→X0050→X0051→X0053→X0056. **X0056 fica em aberto.** O meio da linha seria o nó X0050.
- A cadeia antiga VFIM→X0057→X0058→X0059→X0045 ficou solta: não se liga a nada nas duas pontas.
- **Nenhum trecho da LT se liga a B0122, e o circuito 2 em serviço sumiu.** Todos os blocos estão comentados como "circuit 1" e somam 660 km. A tensão em Ibiúna cai para 0,945 pu, contra 1,05 pu no caso base.
- **Não existe chave de curto nem resistor de falta** ligado a nó algum da LT. A única chave é a de energização.
- A tensão em X0056 é praticamente igual à de VFIM no `stb65_3`, com picos de 1,70 / 1,47 / 1,71 pu. Ou seja, o arquivo ainda simula só a energização.
- Provável causa: conexões soltas no desenho. O ATPDraw cria nós X#### novos para pontas desconectadas, e a corrupção da matriz Ti (Problema 2) é coerente com isso.

### Implicações para o Trabalho 1
1. Os arquivos da Ana servem como **base da rede STB-65**, com fontes, transformadores, cargas e as outras LTs, e como referência do disjuntor de energização. **A LT 122–895 precisa ser remodelada.**
2. É preciso trocar os 2×4 LCCs trifásicos por **4 LCCs de 6 fases**, com os dois circuitos na mesma torre virtual e eixos a ±20 m, nas proporções 1/6–1/3–1/3–1/6. A transposição é feita por troca de fases entre os trechos:
   - casos A e D: mesma sequência nos dois circuitos;
   - caso B: sequências distintas.
3. Caso I (energização): o circuito 1 é energizado por Bateias, como no `stb65_3`, com Ibiúna em aberto. Falta decidir:
   - o instante de fechamento, já que 1 ms é arbitrário. Usar pico de tensão, zero, ou o pior caso por varredura;
   - o lado da energização, já que o enunciado não especifica.
4. Caso II (curto no meio): dividir cada trecho central de 110 km em 2×55 km para expor o nó do meio. O curto vai no circuito 1, com os dois circuitos em operação. Os disjuntores dos dois terminais abrem 100 ms depois do curto. Falta definir o tipo de falta (fase-terra ou trifásica) e a resistência de falta.
5. Para gerar o `.atp`, o ATPDraw precisa usar o solver `tpgigm`, configurado em F10.

Comentário do professor no Classroom (`06_TRABALHO_1_Enunciado/comentário.txt`): "Para o circuito duplo use a configuração 500CDV4". Ele não fala de tipo de falta nem de instante de manobra.

## Etapa 3: LT de 6 fases montada pela linha de comando (12/12/2026)

### Método
- `scripts/lcc_jmarti.py` gera e roda um JMARTI SETUP / LINE CONSTANTS no `tpgigm`, sem passar pelo ATPDraw.
- **Validação:** com a torre E3 trifásica da Ana e 55 km, o `.pch` gerado é **idêntico, número a número, ao bloco do ATPDraw** no `stb65_2` (81 linhas).
- **Corredor (Casos A e B):** a mesma torre E3 duplicada, com eixos em x = −20 m (circuito 1, posições 1–3) e x = +20 m (circuito 2, posições 4–6). São 4 para-raios, em x = −26,2 / −13,8 / +13,8 / +26,2 m.
- `scripts/montar_caso_t1.py` parte do `stb65_3.atp` e troca os 8 LCCs trifásicos por **4 trechos JMarti de 6 fases**, de 55 + 110 + 110 + 55 km. A transposição é feita por troca de ligação entre trechos:
  - circuito 1: ABC→BCA→CAB→ABC;
  - circuito 2: igual no Caso A, ou ABC→CAB→BCA→ABC no Caso B.
- Nós:
  - circuito 1: VFIM (Ibiúna, aberto)→C1J1→**C1J2 (meio, 165 km)**→C1J3→X0044, com disjuntor X0044–B0895;
  - circuito 2: B0122→C2J1→**C2J2 (meio)**→C2J3→B0895.
  - O meio da LT cai exatamente na junção entre os trechos 2 e 3, então não é preciso dividir nenhum trecho para o curto.

### Conferência dos parâmetros (60 Hz, ρ = 1000 Ω·m)

| | r1 | x1 | b1 (µS/km) | r0 | x0 | b0 (µS/km) |
|---|---|---|---|---|---|---|
| E3 sozinha (ATP) | 0,0248 | 0,3096 | 5,279 | 0,370 | 1,129 | 3,017 |
| EPE 500CST3 4×Gannet | 0,0247 | 0,3098 | 5,285 | 0,337 | 1,187 | 3,056 |
| corredor 2×E3, cada circuito (ATP) | 0,0250 | 0,3094 | 5,285 | 0,349 | 0,971 | 3,072 |
| **mútua de seq. zero entre circuitos** | | | | **0,305** | **0,416** | **−0,266** |

Impedâncias em Ω/km. A sequência positiva bate com a EPE (diferença menor que 0,2%). Na sequência zero há 5 a 10% de diferença, que vem da resistividade do solo e do modelo dos para-raios usados pela EPE, que não estão disponíveis. Com 4 para-raios no corredor, o x0 de cada circuito cai para 0,97 Ω/km.

### Caso A-I, primeira rodada: energização do circuito 1 por Bateias, fechamento simultâneo em t = 1 ms (igual ao `stb65_3`)
Arquivos: `caso_A_I/T1_A_I_t1ms.atp`, `.lis` e `A_I_t1ms_tensoes.png`.

| Nó | Sem acoplamento (`stb65_3`) | **Caso A, LCC 6 fases** |
|---|---|---|
| terminal aberto VFIM (A/B/C) | 1,723 / 1,431 / 1,715 | **1,720 / 1,424 / 1,710** |
| terminal fonte, Bateias (A/B/C) | 1,087 / 1,189 / 1,161 | 1,089 / 1,199 / 1,169 |
| Ibiúna B0122 | 1,084 / 1,090 / 1,111 | 1,085 / 1,085 / 1,104 |
| meio do circuito 2 em operação (C2J2) | — | 1,128 / 1,210 / 1,197 |
| tensão induzida no circuito 1 antes do fechamento | 0 (sem acoplamento) | ≈ 0,016 pu (≈ 6,5 kV) |

- Na energização, o acoplamento quase não muda os picos. Isso é esperado: a mútua é sobretudo de sequência zero, e com transposição no mesmo sentido as induções das três fases quase se cancelam.
- **O instante de 1 ms é arbitrário.** O pico depende muito do ponto da onda. Falta fazer a varredura do instante de fechamento, ou uma análise estatística com dispersão entre polos.

## Casos A e B: itens I e II (12/12/2026)

### Premissas adotadas (o enunciado não define; declarar no relatório)
- **I, energização:** o circuito 1 é energizado por Bateias (disjuntor B0895→X0044), com Ibiúna (VFIM) em aberto e o circuito 2 em operação. O fechamento é simultâneo nos 3 polos, **varrendo um ciclo**: t = 20,0 a 36,5 ms, de 0,5 em 0,5 ms (34 simulações por caso). O relatório usa o pior caso por fase.
- **II, curto:** os dois circuitos estão em operação. O curto é **fase-terra franco (R = 0) na fase A do circuito 1, no meio da LT** (165 km, nó C1J2), em t = 20 ms. Os disjuntores dos dois terminais do circuito 1 recebem ordem de abertura em **t = 120 ms** (100 ms de falta) e abrem no primeiro zero de corrente de cada polo, entre 122 e 129 ms (ver `*_II_eventos_chaves.txt`). O curto continua aplicado depois da abertura. Tmax = 250 ms.
- Simulação: dT = 2 µs e gravação a cada passo, com picos exatos na resolução de 2 µs. Rede STB-65 completa (base `stb65_3` da Ana), solver `tpgigm`.
- Casos:
  - A: os dois circuitos ABC→BCA→CAB→ABC;
  - B: circuito 1 ABC→BCA→CAB→ABC e circuito 2 ABC→CAB→BCA→ABC.
- Scripts: `scripts/rodar_t1.py A B` (cerca de 1 min 40 s por caso) e `scripts/comparar_casos.py A B`.
- Saídas por caso, em `caso_A/` e `caso_B/`:
  - `*_I_varredura.csv/.png`, com o pico por nó, fase e instante;
  - `*_I_resumo.csv`;
  - `*_I_pior_caso.png`, com o `.atp` e o `.lis` do pior caso;
  - `*_II_picos.csv`, com os picos por janela: pré-falta, falta, abertura (120–160 ms) e pós-abertura, mais as componentes CC e CA no fim;
  - `*_II_formas_de_onda.png`, com o `.atp` e o `.lis`.

### Tabela comparativa (também em `comparativo.md` e `comparativo.csv`)
| grandeza (pu, pico fase-terra) | Caso A | Caso B |
|---|---|---|
| I: pico max terminal aberto (A/B/C) | 1.812 / 1.894 / 1.855 | 1.798 / 1.885 / 1.856 |
| I: pico medio terminal aberto (A/B/C) | 1.581 / 1.608 / 1.623 | 1.562 / 1.612 / 1.635 |
| I: pico max terminal fonte (A/B/C) | 1.193 / 1.201 / 1.205 | 1.185 / 1.201 / 1.206 |
| I: pico max meio do C2 em operacao (A/B/C) | 1.203 / 1.222 / 1.226 | 1.203 / 1.218 / 1.240 |
| I: induzida no C1 desligado, antes do fechamento (A/B/C) | 0.016 / 0.016 / 0.007 | 0.009 / 0.004 / 0.007 |
| II: terminais C1 Ibiuna durante a falta (A/B/C) | 0.747 / 1.083 / 1.103 | 0.747 / 1.091 / 1.100 |
| II: terminais C1 Ibiuna na abertura 120-160 ms (A/B/C) | 0.576 / 1.632 / 1.269 | 0.580 / 1.607 / 1.270 |
| II: terminais C1 Bateias na abertura 120-160 ms (A/B/C) | 0.574 / 1.647 / 1.256 | 0.572 / 1.620 / 1.280 |
| II: C2 meio durante a falta (A/B/C) | 0.730 / 1.337 / 1.322 | 0.733 / 1.339 / 1.318 |
| II: C2 meio na abertura (A/B/C) | 1.120 / 1.096 / 1.265 | 1.127 / 1.101 / 1.267 |
| II: C1 desligado, carga residual CC no fim (A/B/C) | 0.001 / 1.731 / 1.234 | 0.001 / 1.727 / 1.252 |
| II: C1 desligado, CA induzida pelo C2 no fim (A/B/C) | 0.007 / 0.059 / 0.025 | 0.007 / 0.044 / 0.021 |

Nós: o terminal aberto é VFIM (Ibiúna); o terminal fonte é X0044 (Bateias, lado linha); o meio é C1J2 / C2J2. No item II, VFIM e X0044 são os terminais do circuito 1 do lado da linha.

### Leitura dos resultados
- **I, energização:** o pior caso no terminal aberto é de cerca de 1,89 pu, na fase B com fechamento em 30 ms, em A e em B. A média ao longo do ciclo fica em cerca de 1,6 pu. No terminal fonte o pico fica em torno de 1,2 pu. A transposição distinta (B) praticamente não muda os picos, com diferença de no máximo 0,02 pu: a energização é dominada pela sequência positiva, e a mútua entre circuitos é sobretudo de sequência zero.
- **Tensão induzida no circuito desligado** (aberto nas duas pontas), antes do fechamento: 0,016 / 0,016 / 0,007 pu em A, contra 0,009 / 0,004 / 0,007 pu em B. Os ciclos distintos reduzem a indução em cerca de 45%.
- **II, curto:**
  - durante a falta, a fase A afunda para cerca de 0,75 pu nos terminais. As fases sãs do circuito 2 (sem defeito) sobem até cerca de 1,34 pu no meio da linha;
  - na abertura, os terminais do circuito 1 chegam a 1,63–1,65 pu (fase B) e 1,26–1,28 pu (fase C);
  - depois da abertura, o circuito 1 fica com **carga residual CC** de cerca de 1,73 pu (B) e 1,23–1,25 pu (C). A fase A fica a 0 pu, porque o curto continua aplicado. Por cima da carga residual vem uma **tensão CA induzida pelo circuito 2** de 0,059 / 0,025 pu (A) e 0,044 / 0,021 pu (B). O circuito 2 volta a cerca de 1,03 pu em regime;
  - **A × B:** quase igual nos picos. A CA induzida no circuito desligado é cerca de 25% menor em B.
- **Ressalva:** a carga residual CC do circuito desligado sobe devagar, de cerca de 1,6 para 1,79 pu, entre 130 e 250 ms. Numa linha aberta sem perdas ela deveria ficar constante, então isso provavelmente é artefato do ajuste JMarti em frequências muito baixas (o ajuste vai até 0,01 Hz). Na prática, a carga residual decai pela corrente de fuga dos isoladores. Os picos durante a abertura (120–160 ms) não são afetados.

## Casos C e D (12/12/2026)

### Geometrias (EPE-DEE-NT-012/2018-rev1, Fig. 4-17 e 4-21; arquivo `scripts/torres.py`)
Usei o mesmo critério que a Ana usou na 500CST3, conferido nela:
- para-raios na altura média da estrutura;
- fases abaixo dos para-raios pelas cotas da figura;
- no meio do vão, altura igual à da torre menos a flecha normal média;
- flecha dos para-raios = 80% da dos condutores.

Os para-raios são os mesmos cabos do LCC da Ana.

- **500CDV4 (Caso C), circuito duplo com 4×Rail** (CAA 45/7, Ø 2,959 cm, T/D 0,375, R = 0,0666 Ω/km calibrada pelo r1 da EPE):
  - para-raios a 68,25 m, em x = ±10 m;
  - fases a 59,05 m (x = ±7,6), 48,05 m (x = ±7,9) e 37,05 m (x = ±8,7);
  - feixe quadrado de 1,1 m e flecha de 23,25 m;
  - arranjo da EPE, de cima para baixo: esquerdo A/B/C, direito C/B/A.
- **500CSH7 (Caso D), 6×Rail:** fases horizontais a 36,8 m (x = −6,5 / 0 / +6,5), para-raios a 45,8 m (x = ±15) e flecha de 22,6 m. Feixes da figura:
  - laterais: largura de 2,1 m, altura de 2,6 m e par de cima/baixo a 1,05 m;
  - central: 0,96 × 1,39 m, com par a 0,48 m.
  
  Duas torres com eixos a ±20 m, como no Caso A.

### Conferência com a EPE (60 Hz, ρ = 1000 Ω·m; Ω/km e µS/km)

| | r1 | x1 | b1 | r0 | x0 | b0 | r0m | x0m | b0m |
|---|---|---|---|---|---|---|---|---|---|
| CDV4 (ATP) | 0,0178 | 0,2688 | 6,226 | 0,325 | 1,118 | 3,424 | 0,303 | 0,784 | −1,311 |
| CDV4 (EPE tab. 4-17) | 0,0176 | 0,2693 | 6,222 | 0,289 | 1,191 | 3,413 | 0,272 | 0,842 | −1,316 |
| CSH7 (ATP) | 0,0118 | 0,1904 | 8,715 | 0,340 | 1,134 | 3,153 | | | |
| CSH7 (EPE tab. 4-21) | 0,0118 | 0,1906 | 8,710 | 0,303 | 1,198 | 3,136 | | | |
| corredor 2×CSH7 (ATP) | 0,0120 | 0,1902 | 8,732 | 0,327 | 0,947 | 3,241 | 0,302 | 0,438 | −0,325 |

A sequência positiva bate com a EPE (diferença de até 0,3%). A sequência zero tem a mesma diferença de 5 a 10% vista na 500CST3. A mútua de sequência zero do circuito duplo (x0m ≈ 0,78) é quase o dobro da do corredor a 40 m (≈ 0,42).

### Transposição no Caso C
As posições vão de cima para baixo. "Mesmo sentido" (C_A): em cada posição a fase avança A→B→C nos dois circuitos.
- C_A: esquerdo ABC→BCA→CAB→ABC; direito CBA→ACB→BAC→CBA.
- C_B (ciclos distintos): esquerdo igual; direito CBA→BAC→ACB→CBA.

### Problema no Caso D com JMarti, e a solução adotada (Bergeron)
- **Sintoma:** com JMarti, o circuito desligado do corredor 2×CSH7 aparece com cerca de 1 pu em regime, antes do fechamento.
- **Teste isolado de um trecho de 55 km** (`scripts/teste_trecho_6f.py`): circuito 2 alimentado com 1 pu, circuito 1 aberto. Comparação com a tensão induzida eletrostática calculada à mão (coeficientes de potencial de Maxwell, V1 = −C11⁻¹·C12·V2):

| Trecho de 55 km | analítico | JMarti | Bergeron |
|---|---|---|---|
| corredor 2×E3 | 0,018 / 0,028 / 0,049 | 0,019 / 0,058 / 0,046 | 0,024 / 0,032 / 0,051 |
| CDV4 | 0,114 / 0,045 / 0,059 | 0,126 / 0,052 / 0,036 | — |
| corredor 2×CSH7 | 0,031 / 0,045 / 0,065 | **0,29 / 1,15 / 0,27 (errado)** | 0,031 / 0,044 / 0,064 |

- O erro do JMarti não depende de:
  - faixa ou densidade do ajuste;
  - frequência dos cartões;
  - número de subcondutores (o feixe regular equivalente NB = 6 dá o mesmo resultado);
  - para-raios.
- Ele some quando a fase central sobe 7,5 m. Ou seja, vem da geometria plana do CSH7: os dois circuitos idênticos lado a lado geram modos quase degenerados, e isso quebra a hipótese de matriz de transformação real e constante do JMarti do ATP.
- **Solução:** no Caso D, usar **linha de parâmetros constantes (Bergeron, modal, Ti real a 60 Hz)**, gerada pelo mesmo LINE CONSTANTS (`rodar_bergeron` em `scripts/lcc_jmarti.py`). O teste isolado bate com o analítico.
- Para comparar D com A sem misturar o efeito do modelo, rodei também o **A_berg**: o Caso A com Bergeron.

**Confirmação do artefato do JMarti:** a carga residual CC no circuito desligado (fase B, item II) **sobe** com JMarti (A: 1,58 → 1,76 pu entre 150 e 240 ms) e fica **constante** com Bergeron (A_berg: 1,512 → 1,516; D: 1,794 → 1,797). Então a subida é artefato do ajuste do JMarti em baixa frequência. Nos casos JMarti, a carga residual deve ser lida na janela de 140–160 ms, e não no fim.

### Tabela comparativa A × B × C × D (premissas iguais às dos Casos A e B)
| grandeza (pu, pico fase-terra) | Caso A | Caso B | Caso C_A | Caso C_B | Caso A_berg | Caso D |
|---|---|---|---|---|---|---|
| I: pico max terminal aberto (A/B/C) | 1.812 / 1.894 / 1.855 | 1.798 / 1.885 / 1.856 | 1.823 / 1.959 / 1.852 | 1.775 / 1.924 / 1.858 | 1.853 / 1.917 / 1.861 | 1.783 / 2.024 / 1.833 |
| I: pico medio terminal aberto (A/B/C) | 1.581 / 1.608 / 1.623 | 1.562 / 1.612 / 1.635 | 1.575 / 1.661 / 1.599 | 1.534 / 1.621 / 1.633 | 1.619 / 1.630 / 1.671 | 1.624 / 1.719 / 1.582 |
| I: pico max terminal fonte (A/B/C) | 1.193 / 1.201 / 1.205 | 1.185 / 1.201 / 1.206 | 1.223 / 1.242 / 1.239 | 1.213 / 1.217 / 1.239 | 1.214 / 1.224 / 1.241 | 1.286 / 1.277 / 1.282 |
| I: pico max meio do C2 em operacao (A/B/C) | 1.203 / 1.222 / 1.226 | 1.203 / 1.218 / 1.240 | 1.236 / 1.301 / 1.249 | 1.246 / 1.254 / 1.258 | 1.218 / 1.300 / 1.279 | 1.331 / 1.399 / 1.376 |
| I: induzida no C1 desligado, antes do fechamento (A/B/C) | 0.016 / 0.016 / 0.007 | 0.009 / 0.004 / 0.007 | 0.025 / 0.022 / 0.028 | 0.053 / 0.061 / 0.058 | 0.007 / 0.009 / 0.005 | 0.009 / 0.012 / 0.007 |
| II: terminais C1 Ibiuna durante a falta (A/B/C) | 0.747 / 1.083 / 1.103 | 0.747 / 1.091 / 1.100 | 0.762 / 1.119 / 1.129 | 0.766 / 1.110 / 1.134 | 0.775 / 1.096 / 1.166 | 0.801 / 1.194 / 1.285 |
| II: terminais C1 Ibiuna na abertura 120-160 ms (A/B/C) | 0.576 / 1.632 / 1.269 | 0.580 / 1.607 / 1.270 | 0.557 / 1.684 / 1.369 | 0.566 / 1.633 / 1.393 | 0.644 / 1.607 / 1.235 | 0.589 / 1.947 / 1.347 |
| II: terminais C1 Bateias na abertura 120-160 ms (A/B/C) | 0.574 / 1.647 / 1.256 | 0.572 / 1.620 / 1.280 | 0.585 / 1.692 / 1.369 | 0.573 / 1.639 / 1.392 | 0.615 / 1.604 / 1.254 | 0.589 / 1.945 / 1.270 |
| II: C2 meio durante a falta (A/B/C) | 0.730 / 1.337 / 1.322 | 0.733 / 1.339 / 1.318 | 0.753 / 1.425 / 1.431 | 0.759 / 1.413 / 1.433 | 0.729 / 1.431 / 1.365 | 0.792 / 1.637 / 1.567 |
| II: C2 meio na abertura (A/B/C) | 1.120 / 1.096 / 1.265 | 1.127 / 1.101 / 1.267 | 1.217 / 1.246 / 1.332 | 1.226 / 1.212 / 1.339 | 1.144 / 1.089 / 1.256 | 1.168 / 1.202 / 1.347 |
| II: C1 desligado, carga residual CC no fim (A/B/C) | 0.001 / 1.731 / 1.234 | 0.001 / 1.727 / 1.252 | 0.001 / 1.728 / 1.376 | 0.001 / 1.635 / 1.359 | -0.000 / 1.514 / 1.143 | -0.000 / 1.796 / 1.168 |
| II: C1 desligado, CA induzida pelo C2 no fim (A/B/C) | 0.007 / 0.059 / 0.025 | 0.007 / 0.044 / 0.021 | 0.009 / 0.050 / 0.041 | 0.011 / 0.082 / 0.079 | 0.022 / 0.026 / 0.027 | 0.015 / 0.024 / 0.020 |

Os casos A, B, C_A e C_B usam JMarti. Os casos A_berg e D usam Bergeron. Compare D com A_berg.

### Leitura dos resultados
- **I, energização:**
  - pior caso no terminal aberto: A 1,89 / B 1,89 / C_A 1,96 / C_B 1,92 / A_berg 1,92 / **D 2,02 pu**;
  - no terminal fonte: cerca de 1,2 pu, chegando a 1,29 no D;
  - no meio do circuito em operação: até 1,30 (C) e 1,40 pu (D);
  - **D (LPNE) tem as maiores sobretensões de energização.** A linha tem menor impedância característica de sequência positiva (≈ 243 Ω na E3 contra ≈ 148 Ω na CSH7, √(x1/b1)) e maior capacitância (b1 = 8,7 contra 5,3 µS/km). Ela drena mais corrente de carga e afunda mais a rede durante o transitório.
- **Tensão induzida no circuito desligado, antes do fechamento:**
  - o circuito duplo (C) tem a maior: 0,02–0,03 pu em C_A e 0,05–0,06 pu em C_B;
  - no corredor a 40 m ela fica abaixo de 0,016 pu.
  
  No circuito duplo, os ciclos distintos **aumentaram** a indução, ao contrário do corredor (B < A). Hipótese, não verificada: com o arranjo de baixa reatância da EPE (ABC/CBA), o sentido igual mantém a compensação entre os pares de fases de mesma altura, e o sentido oposto a desfaz em parte dos trechos.
- **II, curto fase-terra no meio:**
  - durante a falta, as fases sãs do circuito sem defeito chegam a 1,34 (A/B), 1,43 (C) e 1,64 pu (D);
  - na abertura, os terminais do circuito com falta chegam a 1,6–1,7 pu nos casos A/B/C e a **1,95 pu no D**;
  - depois da abertura, a CA induzida pelo circuito são no circuito desligado (sobre a carga residual) é maior no C_B, com 0,08 pu.
- **A × A_berg (efeito do modelo de linha):** até 0,1 pu nos picos. O Bergeron amortece menos (não tem dependência da frequência), então dá picos um pouco maiores na energização e não tem o artefato da carga residual.

### Arquivos
`caso_C_A/`, `caso_C_B/`, `caso_D/`, `caso_A_berg/`, com a mesma estrutura dos Casos A e B. Para rodar: `python scripts/rodar_t1.py C_A C_B D A_berg` (cerca de 1,5 min por caso), depois `python scripts/comparar_casos.py A B C_A C_B A_berg D`.

## Complemento: carga residual logo após a abertura (item II)
É a média de 140 a 160 ms no terminal VFIM (fases A / B / C, em pu). É esse o valor usado no relatório, porque nos casos JMarti a carga residual sobe com o tempo (artefato do ajuste).

| Caso | A | B | C_A | C_B | A_berg | D |
|---|---|---|---|---|---|---|
| CC 140–160 ms | 0 / 1,58 / 1,20 | 0 / 1,58 / 1,22 | 0 / 1,62 / 1,29 | 0 / 1,54 / 1,26 | 0 / 1,51 / 1,14 | 0 / 1,79 / 1,17 |

Rascunho do relatório (Claude Docs, mesma conta): https://claude.ai/artifact/JBeKnjLnvLAzWNVDVfGArj

## Correção (12/12/2026, depois da validação do chat)
A "CA induzida no fim" citada nas seções acima estava contaminada pela deriva da carga residual e pelas oscilações da linha aberta, e foi **substituída pela amplitude de 60 Hz** (ajuste por mínimos quadrados, 200–250 ms). Os CSVs `*_II_picos.csv` e o `comparativo.*` foram regenerados, com a carga residual na janela de 140–160 ms. Valores e detalhes estão em `RESPOSTA_CLAUDE_CODE.md`.

## Alinhamento com o material do professor (repo acslima/EEE457) (12/12/2026)

### O que foi usado do repositório
- `data/EPE-DEE-NT-012-2018-rev1.pdf`:
  - geometrias (Fig. 4-17, 4-21 e 4-22);
  - premissas de flecha (20% da RTS em EDS, vão médio de 500 m para 500 kV, Tab. 3-5);
  - tabelas 4-17, 4-21 e 4-22.
- `Transmission_Line_Parameters_All_26_Tables/*.csv`: conferência de z1, y1 e mútuas.
- **`aplicativo-lt/`** (`lt_core.py`, `line_cable_param.czyl_overhead_bundled`, `condutores-caa.csv`): o cálculo de Z/Y do professor, que aceita 1 a 3 circuitos no corredor. Script: `scripts/prof_params.py`, com saída em `prof_params.csv`.
- `sistema_teste/STB65` (arquivo do professor, via `stb65_*`): convenções das LTs montadas pela tabela 4-22.

### Resultados
1. **O ATP e a rotina do professor concordam** quando recebem os mesmos dados (mesmas coordenadas, cabos, flechas e para-raios):
   - x1, b1, r1 e b0 idênticos;
   - x0 e x0m com diferença de até 1,5%;
   - **r0 do ATP 15 a 25% maior**, porque as duas ferramentas usam fórmulas diferentes para o retorno pelo solo (o ATP usa a série de Carson). Isso só afeta o amortecimento dos transitórios de sequência zero.
2. **Convenção adotada = a do STB-65 do professor para as LTs da tabela 4-22** (16 trechos no arquivo dele, incluindo a 122–895):
   - para-raios: 1 OPGW (0,698 Ω/km, Ø 1,33 cm) + 1 EHS 3/8" (4,19 Ω/km, Ø 0,914 cm);
   - flecha da EPE e 80% dela nos para-raios;
   - resistência CC da tabela do professor corrigida para 50 °C.
   
   O aplicativo usa por padrão 2×EHS e calcula a flecha por catenária: 17,84 m (Gannet), 21,31 m (Rail) e 7,35 m (para-raios). Com esses padrões, o x0 fica cerca de 20% acima das tabelas da EPE (por exemplo, 1,43 contra 1,19 Ω/km na 500CST3), enquanto a convenção do STB-65 fica 5% abaixo. Por isso mantive a do STB-65, que é também a que gerou o arquivo-base do trabalho.
3. **Mudança feita:** a resistência do Rail passou de 0,0666 (calibrada pela EPE) para **0,0673 Ω/km**, que é a regra do professor: Rcc a 20 °C de 0,060 (`condutores-caa.csv`) × [1 + 0,00403 × (50 − 20)]. É a mesma regra que dá o 0,0964 do Gannet no STB-65. Também conferi pela tabela dele o diâmetro de 29,59 mm e a alma de 7,4 mm (T/D = 0,375).
   - C_A, C_B e D foram rodados de novo: os picos mudaram no máximo 0,001 pu.
   - r1 passou para 0,0179 (CDV4) e 0,0119 (CSH7), contra 0,0176 e 0,0118 na EPE.
4. **Feixes de 6 subcondutores da 500CSH7:** são exatamente o "feixe elíptico" do aplicativo do professor (laterais a = 1,05 m, b = 1,50 m; central a = 0,48 m, b = 0,80 m).

## 13/12/2026 — Caso A montado na interface do ATPDraw (prints para o relatório)

Mesmo procedimento do T2: o caso foi montado à mão no ATPDraw 7.8, rodado com F2 (solver `tpgigm`) e conferido contra o `.atp` gerado por script.

- **Ponto de partida:** cópia do `stb65_3.acp` da Ana (`C:\ATP\work\T1\atpdraw\`). O original da pasta 07 não foi alterado.
- **LT 122–895:**
  - os LCCs L012a–d (circuito 1) viraram **LCCs de 6 fases**, com o corredor 2×500CST3 colado na aba Data. São 28 condutores: 24 subcondutores Gannet + 4 para-raios, os dados de `lcc_corr_2xE3.txt`, exportados como `corr_2xE3.alc`. Os comprimentos são 55/110/110/55 km, JMarti com os mesmos ajustes da Ana;
  - os LCCs L013a–d (circuito 2) e as transposições deles foram apagados. O circuito 2 passou a usar as fases 4–6 dos mesmos LCCs, com cópias das transposições do circuito 1 (mesmo sentido, como pede o caso A).
- **Conferência do LCC:** o `.pch` que o ATPDraw gerou para o trecho de 55 km é **idêntico linha a linha** ao `corr_2xe3_55km_6f.pch` do script (158 linhas).
- **Renomeação de fases do ATPDraw:** ao fechar o laço B0895 → circuito 2 → B0122, o ATPDraw renomeou as fases da rede inteira, incluindo fontes e transformadores: A do relatório = C no ATPDraw, B = A, C = B. A renomeação é consistente em fontes, transformadores e cargas. Nas demais linhas transpostas da rede, porém, ela gira a posição física das fases na torre (93 trechos de 31 linhas), o que muda o regime em até 0,26% em barras distantes; nos picos da LT 122–895, a diferença é de 0,0004 pu (corrigido na revisão de 13/12). Por isso a chave de curto aparece na "fase C" no diálogo do ATPDraw, que é a fase A do relatório. `scripts/validar_atpdraw_t1.py` identifica essa correspondência pelo ângulo das fontes.
- **Item I:** disjuntor de Bateias fecha os 3 polos em 30 ms, o pior caso da varredura. `atpdraw/T1_casoA_I.acp`.
- **Item II:**
  - disjuntores de Bateias e de Ibiúna fechados desde o início, com ordem de abertura em 120 ms;
  - curto FT por splitter + chave monofásica aterrada, na junção dos trechos b e c (165 km), em 20 ms;
  - Tmax = 250 ms. Arquivo: `atpdraw/T1_casoA_II.acp`.
- **Validação** (`validacao_atpdraw_I.csv` e `validacao_atpdraw_II.csv`): picos em VFIM, B0122 e B0895, ATPDraw × script, com **diferença máxima de 0,0004 pu nos dois itens**. Item I: 1,894 pu na fase B do terminal aberto. Item II: 1,792 pu na fase B em Ibiúna. Formas de onda sobrepostas em `figuras_atpdraw/fig_atpdraw_x_script.png`.
- **Figuras** (`figuras_atpdraw/`):
  - `fig_atpdraw_I_circuito.png` e `fig_atpdraw_II_circuito.png`: metafile do ATPDraw;
  - `fig_atpdraw_*_tela_rede_LT.png`: tela com a barra 895 e a LT;
  - `fig_atpdraw_lcc_model.png`, `fig_atpdraw_lcc_data_1.png` e `fig_atpdraw_lcc_data_2.png` (28 linhas), `fig_atpdraw_lcc_nodes.png`;
  - `fig_atpdraw_I_disjuntor.png` e `fig_atpdraw_II_chave_curto.png`.
- **Arquivos** em `atpdraw/`: `.acp`, `.atp`, `.lis` e `.wmf` dos dois itens. Os `.pl4` ficam em `C:\ATP\work\T1\atpdraw\`.
- **Não montados no ATPDraw:** casos B, C e D. Eles usam o mesmo montador validado aqui.
- **Relatório (13/12, a pedido do Matheus):** incluí no `.docx` o **Apêndice A, "Montagem do Caso A no ATPDraw"**, com as Figuras A1–A6 e a Tabela A1. Acrescentei também uma frase no fim da seção 4, que remete ao apêndice, e a menção às pastas `atpdraw`/`figuras_atpdraw` na seção 11. Nenhum outro texto, figura ou tabela mudou, e as numerações existentes ficaram iguais. O relatório passou de 12 para 16 páginas. O backup do `.docx` anterior está em `C:\ATP\work\T1\atpdraw\Trabalho1_backup_antes_atpdraw.docx`. Atualizei também `ENVIO_Trabalho1`: `.docx`, `.pdf` (gerado pelo Word), `LEIA-ME.txt` e a nova pasta `Anexo_simulacoes_ATP/atpdraw_caso_A`.

## 13/12/2026 — Revisão das simulações (Claude Code)

Detalhes em `REVISAO_SIMULACOES_T1.md`. Resumo:
- Os 12 `.atp` foram auditados (`auditoria_atp.md`): transposições, comprimentos, chaves e instantes conferem, e a rede é idêntica ao `stb65_3`.
- A rede base é idêntica ao `stb65_1` postado no Classroom. O `stb65.acp` do GitHub difere só na fonte G0013 (−5%), com efeito de no máximo 0,008 pu nos picos do Caso A.
- O Ferranti simulado bate com 1/cos(βl) com diferença abaixo de 1%.
- As 72 grandezas do `comparativo.csv` foram recalculadas dos `.pl4` por código independente (dif. ≤ 0,0005 pu). As tabelas do .docx batem com elas.
- `prof_params.py`: corrigida a escala das mútuas de sequência zero (r0m/x0m tinham um fator 1000 a mais e b0m, outro fator 1000 a mais); CSV regenerado.
- Corrigida acima a frase sobre a renomeação de fases do ATPDraw. A do Apêndice A do .docx fica para a revisão de texto.

## Sensibilidade ao modelo de linha: B e C com Bergeron (13/12/2026)
Motivo: revisão do Codex (ver `AVALIACAO_CODEX_T1.md`). Casos novos `B_berg`, `C_A_berg` e `C_B_berg` (`scripts/rodar_t1.py`), comparados em `sensibilidade_C_bergeron.csv`.
- Indução de 60 Hz após a abertura (maior fase), JMarti → Bergeron:
  - A: 0,019 → 0,010
  - B: 0,009 → 0,011
  - C_A: 0,031 → 0,031
  - C_B: 0,068 → 0,065

  No corredor, A e B se igualam com Bergeron. No circuito duplo, a duplicação com a transposição de B se confirma.
- Teste de 55 km do CDV4 com Bergeron: 0,119 / 0,046 / 0,039. É próximo do JMarti (0,126 / 0,051 / 0,036): o defeito do JMarti é só das geometrias planas.
- Regime de 60 Hz do C2 durante a falta: igual nos dois modelos (≤ 0,004 pu).
- Picos:
  - maiores picos: até 0,07 pu de diferença;
  - circuito são durante a falta: até 0,12 pu;
  - carga residual: até 0,30 pu (C_B, fase C).
