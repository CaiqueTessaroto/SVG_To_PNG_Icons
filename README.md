# Gerador de Ícones PNG a partir de SVG

Script em Python que converte um arquivo `favicon.svg` em ícones PNG de vários tamanhos (16, 32, 48 e 128 px), úteis para favicons de sites e ícones de extensões de navegador.

## Como funciona

1. Lê o conteúdo do arquivo `favicon.svg` na pasta atual.
2. Renderiza o SVG para cada tamanho definido na lista `[16, 32, 48, 128]` usando a biblioteca [`resvg-py`](https://pypi.org/project/resvg-py/).
3. Salva cada resultado como `icon<tamanho>.png`.

## Requisitos

- Python 3.8 ou superior
- Biblioteca `resvg-py`

## Instalação

```bash
pip install resvg-py
```

> Dica: use um ambiente virtual (`python -m venv .venv`) para manter as dependências isoladas.

## Uso

1. Coloque o arquivo `favicon.svg` na mesma pasta do script.
2. Execute:

```bash
python gerar_icones.py
```

(substitua `gerar_icones.py` pelo nome real do seu arquivo)

Ao finalizar, será exibida a mensagem:

```
Ícones PNG gerados com sucesso!
```

## Estrutura de arquivos

Antes:

```
.
├── gerar_icones.py
└── favicon.svg
```

Depois:

```
.
├── gerar_icones.py
├── favicon.svg
├── icon16.png
├── icon32.png
├── icon48.png
└── icon128.png
```

## Personalização

| O que alterar | Onde |
|---|---|
| Arquivo SVG de entrada | variável `svg_path` (`Path("favicon.svg")`) |
| Tamanhos gerados | lista `[16, 32, 48, 128]` no `for` |
| Nome dos arquivos de saída | `Path(f"icon{size}.png")` |

Exemplo para gerar também 64 px e 256 px:

```python
for size in [16, 32, 48, 64, 128, 256]:
```

## Problemas comuns

- **`FileNotFoundError: favicon.svg`**: execute o script na pasta onde o SVG está ou ajuste o caminho em `svg_path`.
- **`ModuleNotFoundError: No module named 'resvg_py'`**: instale a dependência com `pip install resvg-py`.
- **Ícone cortado ou distorcido**: os PNGs são gerados em formato quadrado (largura = altura). Verifique se o `viewBox` do SVG também é quadrado.

## Licença

Defina aqui a licença do seu projeto (por exemplo, MIT).