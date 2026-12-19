# Versió en castellà de l'esquema de la unitat 3 (5é de Primària: La divisió. Múltiples i divisors).
# Tot el text és a esquema.py en les dues llengües (T(valencià, castellà)): aquest fitxer només l'executa amb FM_LANG=es.
# Ús: python3 esquema-es.py && pdflatex t3-esquema-es.tex (dues vegades)
import os, runpy
os.environ['FM_LANG'] = 'es'
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esquema.py'), run_name='__main__')
