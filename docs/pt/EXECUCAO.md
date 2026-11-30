# Executar o simulador / Running the simulator

Requisitos: Python 3.10+ (sem dependências externas).

\`\`\`bash
PYTHONPATH=src python -m zeus.hybrid_model
PYTHONPATH=src python -m unittest discover -s tests -v
\`\`\`

O modelo contabiliza energia solar, inercial, termoelétrica, RF e aerodinâmica, descontando consumo 24 h, fuga da bateria, perdas de conversão e USB-C. As entradas são **hipóteses**, não medições. \`200 lux\` identifica uma condição experimental; o parâmetro elétrico é uma densidade de potência assumida, a ser medida.

O teste do código Python para o pacote local de transferência passou em oito testes em 30/11/2026. Verifique novamente o arquivo publicado ao executar em seu próprio ambiente.
