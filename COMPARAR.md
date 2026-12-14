# comparação de seções PE

adicionei [section_diff.py](section_diff.py) ao fork de [pefile](https://github.com/erocarrera/pefile). com Python 3, na raiz do repositório:

```sh
python section_diff.py terceiro.exe quarto.exe
```

usei os dois programas de [desafios-re](https://github.com/tampingforyou/desafios-re/blob/main/PALAVRAS.md). no meu teste, cinco seções mudaram, incluindo .text. repetir o mesmo arquivo nos dois argumentos deu três listas vazias.

o relatório em JSON agrupa os hashes SHA-256 dos dados brutos por nome de seção, na ordem em que aparecem. inclui o preenchimento em disco. mudanças só nos cabeçalhos ou fora das seções podem passar despercebidas. duas listas de seções iguais não garantem arquivos idênticos.
