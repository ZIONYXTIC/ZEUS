# ZEUS — Protocolo de experimentos falsificáveis

## Segurança e configuração
Usar equipamentos isolados, sem aterramento ou fio ao solo; fontes ambientais reais e identificadas; bloqueio de corrente reversa, limitador de corrente, BMS adequado, fusível e proteção térmica. Não ligar célula experimental à bateria interna do smartphone. Instrumentação externa deve ser galvanicamente isolada e sua energia NÃO deve alimentar o dispositivo sob ensaio.

**Potência elétrica:** medir pares sincronizados (V,I) no mesmo circuito e mesma referência temporal: `E_Wh = soma(V_i*I_i*delta_t_s)/3600`. Anotar tensão em circuito aberto separadamente. Medir energia no armazenamento e na carga USB, não apenas tensão de capacitor.

## Matriz de testes
| ID | Posição/condição | Controle | Resultado falsificável |
| --- | --- | --- | --- |
| PV-01 | Painel 80 cm² a 1000 W/m² | tampa opaca e célula de referência | curva I-V, Pmax, Wh líquidos e temperatura |
| PV-02 | 50, 200 e 1000 lux, LED com espectro documentado | escuridão, luxímetro, referência espectral | potência útil sob carga |
| PV-03 | sombra; mão cobre 75%; bolso | fotocélula descoberta | perdas ópticas reais |
| MO-01 | na mão, caminhar, agitar | massa travada | potência acima do controle e custo mecânico |
| MO-02 | mesa vibrando; mesa sem vibração | excitação desligada, acelerômetro isolado | potência proporcional ao movimento relativo |
| MO-03 | suspenso, escuro, imóvel | massa travada e blindagem | geração mecânica de fundo indistinguível de zero |
| TH-01 | contato com a pele, 25/28/30°C | faces em equilíbrio térmico | energia de origem térmica com gradiente medido |
| AIR-01 | ar 0,2–5 m/s | ausência de fluxo | partida e potência sob carga |
| RF-01 | antena e retificador passivo | terminador RF e blindagem | potência RF líquida acima do ruído |
| GEO-01 | ferrite oca/sólida, orientações e controle térmico | amostra cega, troca de cabos e polaridade | replicação independente |
| ST-01 | bateria/supercapacitor 72h | dispositivo desconectado | fuga, partida a frio e descarga |
| SYS-01 | operação 72h de sensor | sem fonte de laboratório conectada | saldo Wh líquido positivo com carga útil |
| USB-01 | USB-C a 5 V e carga eletrônica | conversor desabilitado | corrente, energia, conformidade e temperatura |

## Critérios
- Informar incerteza instrumental, área ativa, luz/espectro, frequência, aceleração, gradiente térmico, carga e condições.
- Atribuir ao gerador somente energia que desapareça no controle e que seja entregue a uma carga real.
- Rejeitar alegações de geração contínua se não houver fonte externa de fluxo energético e medições independentes.
- Preservar registros CSV brutos e scripts com hash/versionamento.
