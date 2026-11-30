# ZEUS — Guia técnico (PT-BR)

**Data da consolidação:** 30/11/2026 · **Organização:** ZIONYX Tecnologia
**Situação:** pesquisa e simulação; não há protótipo físico independente validado.

## 1. Objetivo e restrições
Criar um módulo portátil de até aproximadamente 150 × 75 × 15 mm, funcionando na mão, sobre mesa ou suspenso, sem conexão à terra, sem alimentação oculta e sem prometer geração perpétua. O objetivo inicial é alimentar sensores intermitentes. A recarga auxiliar de smartphone é um objetivo distinto, sujeito a uma bateria de referência de 15 Wh.

## 2. Arquitetura ZEUS-HYBRID 1.0
- **Fotovoltaica:** face ativa de 80 cm²; alternativa destacável/dobrável de 160–240 cm². Entrada própria com MPPT caracterizado.
- **Movimento:** massa interna e mola, transdução por ímã/bobina, piezo ou tribo. Retificação e condicionamento próprios. O trabalho mecânico vem de movimento relativo externo.
- **Termoeletricidade:** apenas se houver fluxo de calor e gradiente entre as faces do termogerador. Arrefecimento/fluxo de ar podem aumentar o gradiente, mas não substituem a fonte térmica.
- **RF, ar e campos ambientais:** linhas experimentais separadas; excluir fontes clandestinas de rede elétrica.
- **ZEUS-ADAPTIVE:** eletrônica de consumo ultrabaixo e chaveamento condicionado a energia disponível.
- **ZEUS-STORAGE:** armazenamento protegido de baixa fuga, monitoramento térmico, bloqueio de retorno, fusível; saída USB-C regulada, apenas quando houver energia suficiente.

**Não conectar diretamente os terminais dos captadores.** A obtenção de 5 V em circuito aberto não demonstra corrente disponível nem carregamento de smartphone. Em dispositivos comerciais, validar negociação e limites da interface USB-C.

## 3. Equações e parâmetros
```
P_PV,bruta = irradiancia_W_m2 × area_m2 × eficiencia_PV
P_inercial,DC = 0.5 × c_eletrico × (2*pi*f*X)^2 × eta_transducao
E_armazenada = soma(P_fonte × horas × eta_condicionamento × eta_carga)
                 - consumo_controlador × 24h - V_armazenamento × I_fuga × 24h
E_USB = max(0, E_armazenada) × eta_descarga × eta_USB
I_USB,media = P_USB/5 V
```
Cenário nominal e hipotético: área 80 cm² = 0,008 m²; sol de 1.000 W/m²; eficiência da célula 22%; MPPT 80%; carga 90%; descarga 90%; USB 85%; repouso 5 µW; fuga 1 µA a 3,7 V. A saída potencial em 1h de sol padrão é aproximadamente **0,969 Wh**, equivalente a **6,46% energéticos** de 15 Wh, antes das perdas internas do telefone. Não é uma medição.

**Luz de 200 lux:** lux descreve iluminância fotométrica; NÃO corresponde a um W/m² fixo nem implica uma densidade elétrica uniforme. Simule 2 e 17 µW/cm² exclusivamente como cenários condicionais, verificando curvas I-V e espectro do módulo real. Com 2 µW/cm², 80 cm² e 8h, depois de eletrônica e fuga durante 24h, resultam cerca de **0,545 mWh** USB potenciais.

## 4. ZEUS-MOTION
Modelo de massa oscilante: `m x'' + c x' + k x = -m y''`. Para m=10g, X=±5mm, f=4Hz, c_e=0,020 N·s/m e rendimento 45%, o modelo condicionado prevê 71,1 µW DC; energia cinética máxima 79 µJ; força inercial de pico 31,6 mN. Essa amplitude deve ser medida; não presumir que toda caminhada a produza. Sem movimento relativo contínuo, a geração mecânica média sustentada é zero. A energia de excitação vem de quem move o dispositivo ou do ambiente.

**Giroscópio** é detector de rotação, não fonte de energia. Registrar seu consumo e evitar deixá-lo ligado se superar a geração. Ressonância mecânica não afasta limites de curso, colisão e amortecimento.

## 5. ZEUS-GEO, Tesla e sustentabilidade física
A rotação terrestre de ~7,292 × 10⁻⁵ rad/s e a órbita ~29,8 km/s não implicam energia elétrica extraível de aparelho que acompanha a Terra. Pesquisa de ferrite: Chyba, Hand e Chyba (2025), contestação de Wijngaarden e resposta dos autores (junho/2026) — interpretação controversa, potência sub-picowatt e nenhuma validação para celular. Atribuir 0 W geofísicos ao orçamento comercial até replicação independente.

As patentes de Tesla US685957A e US685958A tratam de coleta de radiação externa; US645576A trata de transmissão por uma fonte geradora. Aterramento na patente não é fonte infinita nem mecanismo aceitável para o protótipo portátil.

## 6. Limitações e próximos passos
- Preferir painel separável: a traseira do telefone sofre sombreamento por mão/bolso e aquecimento por radiação; manter bateria e telefone protegidos da insolação térmica.
- Medir tensões **e correntes simultâneas sob carga**, integrar potência no tempo e medir autodescarga.
- Ensaiar repouso, caminhada, agitação, mesa com/sem vibração, suspensão, 50/200/1000 lux, 1000 W/m², sombra e escuro.
- Em qualquer cenário com energia negativa, o USB-C deve ficar desligado. Cenários hipotéticos não comprovam autonomia.
- Ver [protocolo](EXPERIMENTOS.md), [fontes](REFERENCIAS.md), [histórico](HISTORICO.md) e [modelo Python](../../src/zeus/hybrid_model.py).
