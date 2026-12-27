# DVCS: fork para uso com o módulo SV

O DVCS permite que programas em Python usem as rotinas do Dosvox (fala, teclado, tela, menus), como fazem os programas nativos em Delphi.

Este é um fork do DVCS de Thiago Seus, com o objetivo de usá-lo com o módulo `sv` (semântica do Scriptvox), sem precisar do Dosvox instalado.

## O que este fork acrescenta

- **Código do Tradutor do Dosvox** (pasta `tradutor/`), usado na compilação.
- **Arquivo de configuração próprio:** `sintInic` aceita o caminho de um `.ini` (como o `config.ini`), com as opções de voz e de tela.
- **Funciona sem a pasta de letras:** o eco da digitação e o `soletra` usam a SAPI, e uma tecla nova corta o eco anterior.
- **Maiúsculas em tom mais agudo** no eco e no `soletra` (opcional).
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

Deixe `_dvcs.pyd`, `dvcs.py`, `sv.py`, `menu.py`, `som.py` e `config.ini` na pasta do seu programa.

```python
from pathlib import Path
import sv
sv.inicia(arq_config=str(Path(__file__).with_name("config.ini")))
sv.fala("Qual é o seu nome?")
nome = sv.le()
sv.termina(f"Até mais, {nome}!")
```

Use sempre o caminho completo do `.ini`. Com um caminho relativo, o Windows procura o arquivo na pasta dele, e não na do programa.

## Configuração (`config.ini`)

```ini
[TRADUTOR]
sapi = SIM
velocidade = 3

[SERVFALA]
tiposapi = 5
voz = 1
velocidade = 0
tom = 0
tommaiuscula = 6

[VIDEO]
CORFUNDO = 15
CORLETRA = 1
FONTE = Lucida Console
PESOLETRA = 700
CANTOTELA = SIM
```

O que não estiver no arquivo passado ao `sv.inicia` é procurado no `Dosvox.ini`, quando ele existe.

### Voz

| Item | Para que serve |
| --- | --- |
| `TRADUTOR / sapi` | `SIM` usa a voz SAPI |
| `TRADUTOR / velocidade` | velocidade do Tradutor, de 1 a 5 |
| `TRADUTOR / dirletras` | pasta das letras gravadas (opcional) |
| `SERVFALA / tiposapi` | versão da SAPI (use 5) |
| `SERVFALA / voz` | número da voz, a partir de 1 |
| `SERVFALA / velocidade` e `tom` | ajustes da voz SAPI |
| `SERVFALA / tommaiuscula` | quanto o tom sobe nas maiúsculas, de -10 a 10 (0 ou ausente: igual) |

Quando existe um WAV para o caractere na pasta de letras, ele é tocado no lugar da SAPI. O `tommaiuscula` só vale para a SAPI 5, e algumas vozes podem ignorá-lo.

### Tela (`[VIDEO]`)

| Item | Para que serve |
| --- | --- |
| `CORFUNDO` e `CORLETRA` | cores do fundo e da letra, de 0 a 15 |
| `TABCORES` | troca a ordem das 16 cores |
| `CORESFIXAS` | `SIM` impede o programa de mudar as cores |
| `FONTE` | nome da fonte |
| `LARGURALETRA` e `ALTURALETRA` | tamanho da letra; em branco, segue a resolução da tela |
| `PESOLETRA` | espessura da letra (700 é negrito) |
| `CANTOTELA` | `SIM` abre a janela no tamanho normal; `NAO` abre maximizada |
| `LENTO` | `SIM` muda o modo de rolagem da tela |

Para ampliação de baixa visão, use `AMPLIACAO` (0 a 10) na seção `[BAIXAVISAO]`.

## Escolher a voz

Rode `python teste_escolha_sapi.py`: ele lista as vozes em um menu, grava a escolhida no `config.ini` e passa a usá-la. Ao gravar, os comentários do arquivo são apagados. Para apenas listar, rode `python teste_sapi.py`.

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

## Compilação

O projeto é `src/_dvcs.dpr` (32 bits, modo Delphi), com `tradutor/` no caminho de busca das unidades. Depois de compilar, renomeie `_dvcs.dll` para `_dvcs.pyd`.

- **Fontes do Dosvox:** o repositório traz só o `tradutor/`, que foi alterado. As demais unidades, como `uttsLiane` e `uttsUtils` (usadas por `tradutor/dvserpro.pas`), vêm dos fontes adaptados para Free Pascal: [winvfont.zip](https://intervox.nce.ufrj.br/~roger/winvfont.zip). Coloque-as no caminho de busca.
- **Scripts:** `wrapdvscript` está fora da compilação porque depende de `dvscript` e `interp`, ausentes aqui. Por isso não há `executaScript`.

## Problemas comuns

- **A tela não aparece:** `sv.fala` não abre a janela; ela surge quando o programa escreve ou lê algo.
- **As cores e a fonte não mudam:** confira se o programa passa o `config.ini` para `sv.inicia` e se o `_dvcs.pyd` é o recém-compilado.

## Créditos e licença

- DVCS: Thiago Seus, com contribuições de Fabiano Ferreira, Gustavo Fernandes e Gabriel Schuck.
- Dosvox e Tradutor: José Antonio Borges e equipe (NCE/UFRJ).
- Adaptação dos fontes para Free Pascal: Roger Ilan.
- Fork e módulo `sv`: Caio Gustavo Rodrigues Grizosto.

O DVCS é distribuído sob a LGPL versão 3 (veja `LICENSE.txt`). O código em `tradutor/` mantém a autoria e as condições de seus autores originais.
