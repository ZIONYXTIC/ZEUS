# Run the scientific model

Requirements: Python 3.10+, standard library only.

\`\`\`bash
PYTHONPATH=src python -m zeus.hybrid_model
PYTHONPATH=src python -m unittest discover -s tests -v
\`\`\`

The conditional model accounts for solar, motion, thermal, airflow and RF input with storage, standby, leakage, conversion and USB-C losses. Indoor \`lux\` is an experimental illuminance condition, **never** a universal conversion to electrical W/cm².

The separately prepared local transfer bundle passed eight numerical tests on 2026-11-30. Please re-run tests against the committed source.
