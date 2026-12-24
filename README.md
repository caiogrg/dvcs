# DVCS: fork para uso com o módulo SV

O DVCS permite que programas em Python usem as rotinas do Dosvox (fala, teclado, tela, menus), como fazem os programas nativos em Delphi.

Este é um fork do DVCS de Thiago Seus, com o objetivo de usá-lo com o módulo `sv` (semântica do Scriptvox), sem precisar do Dosvox instalado.

## O que este fork acrescenta

- **Código do Tradutor do Dosvox** (pasta `tradutor/`), usado na compilação.
- **Arquivo de configuração próprio:** `sintInic` aceita um terceiro parâmetro, o caminho de um `.ini` (como o `sint.ini`), de onde lê a voz.
- **`wrapdvsapi`:** permite listar as vozes SAPI e, junto com `sintReinic`, trocar de voz.
- **`screenSize()`:** tamanho da tela em colunas e linhas.
- **`sv.py`:** comandos no estilo do Scriptvox (`escreve`, `fala`, `le`, `toca`, `tela`...).
- **`menu.py`:** menu navegável por teclado, com colunas, rolagem e busca.
- **`som.py`:** toca WAV e MP3 pelo MCI do Windows.

## Requisitos

- Windows.
- Python **32 bits**, 3.10 ou mais recente (o `_dvcs.pyd` é uma biblioteca de 32 bits).
- Uma voz SAPI instalada.

## Primeiro programa

Deixe `_dvcs.pyd`, `dvcs.py`, `sv.py`, `menu.py`, `som.py` e `sint.ini` na pasta do seu programa.

```python
from pathlib import Path
import sv
sv.inicia(arq_config=str(Path(__file__).with_name("sint.ini")))
sv.fala("Qual é o seu nome?")
nome = sv.le()
sv.termina(f"Até mais, {nome}!")
```

Use sempre o caminho completo do `.ini`. Com um caminho relativo, o Windows procura o arquivo na pasta dele, e não na do programa.

## Configuração da voz (`sint.ini`)

```ini
[TRADUTOR]
sapi = SIM
velocidade = 3
dirletras = C:\Winvox\som\letras

[SERVFALA]
tiposapi = 5
voz = 6
velocidade = 0
tom = 0
```

| Item | Para que serve |
| --- | --- |
| `TRADUTOR / sapi` | `SIM` usa a voz SAPI |
| `TRADUTOR / velocidade` | velocidade do Tradutor, de 1 a 5 |
| `TRADUTOR / dirletras` | pasta das letras gravadas |
| `SERVFALA / tiposapi` | versão da SAPI (use 5) |
| `SERVFALA / voz` | número da voz, a partir de 1 |
| `SERVFALA / velocidade` e `tom` | ajustes da voz SAPI |

## Escolher a voz

Rode `python teste_escolha_sapi.py`: ele lista as vozes em um menu, grava a escolhida no `sint.ini` e passa a usá-la. Para apenas listar, rode `python teste_sapi.py`.

No seu programa, depois de `sv.inicia`:

```python
for i in range(1, sv.sapiNumVozes() + 1):
    sv.escreve(f"{i}: {sv.sapiInfo(i)}")
sv.sintReinic(3, True, 5, 2, 0, 0)  # veloc, usaSapi, tipoSapi, voz, velSapi, tomSapi
```

| Função | Retorno |
| --- | --- |
| `sapiNumVozes()` | quantidade de vozes SAPI |
| `sapiInfo(indice)` | nome da voz, com índice a partir de 1 |

## Organização

| Caminho | Conteúdo |
| --- | --- |
| `src/` | código Pascal dos wrappers |
| `tradutor/` | código do Tradutor do Dosvox |
| `exemplos/` | exemplos do DVCS |
| `manual.txt` | referência das funções do DVCS |

## Compilação e estado atual

O projeto é `src/_dvcs.dpr` (32 bits, modo Delphi), com `tradutor/` no caminho de busca das unidades.

- **Unidades que não estão no repositório:** `uttsLiane` e `uttsUtils`, usadas por `tradutor/dvserpro.pas`. Elas precisam estar no seu caminho de busca.
- **Scripts:** `wrapdvscript` está fora da compilação porque depende de `dvscript` e `interp`, ausentes aqui. Por isso não há `executaScript`.
- **`_dvcs.pyd`:** o arquivo incluído é anterior a essas mudanças e não tem `obtemNomeArq`. Recompile para atualizá-lo.
- `teste_sv.py` usa um caminho fixo para o `sint.ini`; ajuste-o antes de rodar.

## Créditos e licença

- DVCS: Thiago Seus, com contribuições de Fabiano Ferreira, Gustavo Fernandes e Gabriel Schuck.
- Dosvox e Tradutor: José Antonio Borges e equipe (NCE/UFRJ).
- Fork e módulo `sv`: Caio Gustavo Rodrigues Grizosto.

O DVCS é distribuído sob a LGPL versão 3 (veja `LICENSE.txt`). O código em `tradutor/` mantém a autoria e as condições de seus autores originais.
