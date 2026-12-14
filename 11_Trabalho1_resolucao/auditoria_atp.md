# Auditoria dos .atp do Trabalho 1

Gerado por `scripts/auditar_atp_t1.py`. Letras = fase da rede ligada a cada condutor (C1 = condutores 1-2-3, C2 = 4-5-6), trechos a->d a partir de Ibiuna.

**Resultado: 12 de 12 arquivos sem problema.**

## A - item I (JMarti) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC) -> ok
- blocos iguais aos .pch corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## A - item II (JMarti) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC) -> ok
- blocos iguais aos .pch corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## B - item I (JMarti) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/CAB/BCA/ABC (esperado ABC/CAB/BCA/ABC) -> ok
- blocos iguais aos .pch corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## B - item II (JMarti) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/CAB/BCA/ABC (esperado ABC/CAB/BCA/ABC) -> ok
- blocos iguais aos .pch corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## C_A - item I (JMarti) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/ACB/BAC/CBA (esperado CBA/ACB/BAC/CBA) -> ok
- blocos iguais aos .pch cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## C_A - item II (JMarti) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/ACB/BAC/CBA (esperado CBA/ACB/BAC/CBA) -> ok
- blocos iguais aos .pch cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## C_B - item I (JMarti) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/BAC/ACB/CBA (esperado CBA/BAC/ACB/CBA) -> ok
- blocos iguais aos .pch cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## C_B - item II (JMarti) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/BAC/ACB/CBA (esperado CBA/BAC/ACB/CBA) -> ok
- blocos iguais aos .pch cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## A_berg - item I (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC) -> ok
- blocos iguais aos .pch berg_corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## A_berg - item II (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC) -> ok
- blocos iguais aos .pch berg_corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## D - item I (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC) -> ok
- blocos iguais aos .pch berg_corr_2xcsh7_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## D - item II (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC) -> ok
- blocos iguais aos .pch berg_corr_2xcsh7_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## B_berg - item I (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/CAB/BCA/ABC (esperado ABC/CAB/BCA/ABC) -> ok
- blocos iguais aos .pch berg_corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## B_berg - item II (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: ABC/CAB/BCA/ABC (esperado ABC/CAB/BCA/ABC) -> ok
- blocos iguais aos .pch berg_corr_2xe3_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## C_A_berg - item I (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/ACB/BAC/CBA (esperado CBA/ACB/BAC/CBA) -> ok
- blocos iguais aos .pch berg_cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## C_A_berg - item II (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/ACB/BAC/CBA (esperado CBA/ACB/BAC/CBA) -> ok
- blocos iguais aos .pch berg_cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok

## C_B_berg - item I (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.1 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/BAC/ACB/CBA (esperado CBA/BAC/ACB/CBA) -> ok
- blocos iguais aos .pch berg_cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0895A-X0044A fecha 0.03 abre 1000; B0895B-X0044B fecha 0.03 abre 1000; B0895C-X0044C fecha 0.03 abre 1000 -> ok

## C_B_berg - item II (Bergeron) OK

- dT = 2e-06 s, Tmax = 0.25 s; trechos de 6 fases: 4
- nos C1: VFIM -> C1J1 -> C1J2 -> C1J3 -> X0044; nos C2: B0122 -> C2J1 -> C2J2 -> C2J3 -> B0895
- transposicao C1: ABC/BCA/CAB/ABC (esperado ABC/BCA/CAB/ABC); C2: CBA/BAC/ACB/CBA (esperado CBA/BAC/ACB/CBA) -> ok
- blocos iguais aos .pch berg_cdv4_55/110/110/55 km: sim
- restante da rede igual ao stb65_3 da Ana: sim
- chaves: B0122A-VFIMA fecha -1 abre 0.12; B0122B-VFIMB fecha -1 abre 0.12; B0122C-VFIMC fecha -1 abre 0.12; B0895A-X0044A fecha -1 abre 0.12; B0895B-X0044B fecha -1 abre 0.12; B0895C-X0044C fecha -1 abre 0.12; C1J2A-terra fecha 0.02 abre 1000 -> ok
