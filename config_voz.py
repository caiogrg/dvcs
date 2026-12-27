# -*- coding: utf-8 -*-
"""Menu "configurar voz": troca o tipo de SAPI, a voz, a velocidade e o tom, e grava no config.ini.
No programa: config_voz.configura_voz(CONFIG), com o mesmo arquivo passado ao sv.inicia."""
import ctypes  # biblioteca padrão: chama funções de DLLs
from pathlib import Path
import sv
from menu import Menu
TIPOS = {5: "SAPI 5", 4: "SAPI 4", 3: "Liane"}  # o tipo 3 é a LianeTTS: só com o Dosvox instalado

# --- arquivo ---
# funções do próprio Windows: mudam só a linha da chave e preservam os comentários do .ini
def le_item(config, secao, chave, padrao=0) -> int:
    valor = ctypes.create_unicode_buffer(32)  # espaço de 32 letras onde o Windows escreve a resposta
    caminho = str(Path(config).resolve())  # caminho completo; só o nome faria procurar em C:\\Windows
    ctypes.windll.kernel32.GetPrivateProfileStringW(secao, chave, str(padrao), valor, 32, caminho)
    try: return int(valor.value)
    except ValueError: return padrao
def grava_item(config, chave, valor):
    caminho = str(Path(config).resolve())
    # a função devolve zero quando não consegue gravar
    if not ctypes.windll.kernel32.WritePrivateProfileStringW("SERVFALA", chave, str(valor), caminho):
        sv.escreve("Não foi possível gravar a configuração.")

# --- fala ---
def reinicia(config, tipo, voz, velocidade=0, tom=0):
    sv.sintReinic(le_item(config, "TRADUTOR", "velocidade", 3), True, tipo, voz, velocidade, tom)
# reinicia a síntese com o que está no arquivo, para a mudança valer na hora
def aplica(config):
    reinicia(config, le_item(config, "SERVFALA", "tiposapi", 5), le_item(config, "SERVFALA", "voz", 1),
        le_item(config, "SERVFALA", "velocidade"), le_item(config, "SERVFALA", "tom"))

# --- menus ---
# mostra um menu já focado na opção atual; devolve a posição escolhida, ou None se cancelar (Esc)
def escolhe(titulo, itens, atual=0):
    sv.tela(1, 1, limpa=True)
    sv.escreve(titulo, mudo=True)
    sv.fala(titulo)
    menu = Menu(1, 3, itens=itens, por_posicao=True)
    menu.idx = atual if 0 <= atual < len(itens) else 0
    tecla, item = menu.executa()
    return menu.idx if tecla == sv.ENTER else None

def muda_voz(config):
    tipo_salvo = le_item(config, "SERVFALA", "tiposapi", 5)
    tipos = list(TIPOS)
    atual = tipos.index(tipo_salvo) if tipo_salvo in tipos else 0
    posicao = escolhe("Escolha o tipo de voz.", list(TIPOS.values()), atual)
    if posicao is None: return
    tipo = tipos[posicao]
    # só dá para listar as vozes de um tipo depois de iniciar a síntese com ele
    reinicia(config, tipo, 1)
    total = sv.sapiNumVozes() if sv.SAPIPresente() else 0
    if not total:
        aplica(config)  # volta para a voz salva antes de avisar
        return sv.fala(f"{TIPOS[tipo]} não está disponível neste computador.")
    itens = [f"{i}: {sv.sapiInfo(i)}" for i in range(1, total + 1)]
    voz_atual = le_item(config, "SERVFALA", "voz", 1) - 1 if tipo == tipo_salvo else 0
    posicao = escolhe("Escolha a voz.", itens, voz_atual)
    if posicao is None: return aplica(config)
    grava_item(config, "voz", posicao + 1)  # as vozes são numeradas a partir de 1
    if tipo != tipo_salvo:
        grava_item(config, "tiposapi", tipo)
        grava_item(config, "velocidade", 0)  # as faixas mudam entre os tipos; 0 é o padrão da voz
        grava_item(config, "tom", 0)
    aplica(config)
    sv.fala(f"Voz escolhida: {sv.sapiInfo(posicao + 1)}")
# até 21 valores entre o mínimo e o máximo: na SAPI 5 e na Liane dá de -10 a 10

def valores_entre(minimo, maximo):
    return sorted({round(minimo + (maximo - minimo) * i / 20) for i in range(21)})
# velocidade e tom funcionam igual: muda a chave do config.ini, a posição na resposta e as frases
def muda_valor(config, chave, indice, titulo, frase):
    if not sv.SAPIPresente(): return sv.escreve("A SAPI não está disponível.")
    param = sv.sapiPegaParam()  # [velocidade, tom, minVeloc, maxVeloc, minTom, maxTom]
    atual, minimo, maximo = param[indice], param[2 + 2 * indice], param[3 + 2 * indice]
    valores = valores_entre(minimo, maximo)
    if len(valores) < 2: return sv.fala("Esta voz não permite esse ajuste.")
    mais_perto = min(range(len(valores)), key=lambda i: abs(valores[i] - atual))
    posicao = escolhe(titulo, [str(v) for v in valores], mais_perto)
    if posicao is None: return
    grava_item(config, chave, valores[posicao])
    aplica(config)
    sv.fala(frase.format(valores[posicao]))

def muda_velocidade(config):
    muda_valor(config, "velocidade", 0, "Escolha a velocidade.", "Velocidade {}. Esta é a fala nesta velocidade.")
def muda_tom(config):
    muda_valor(config, "tom", 1, "Escolha o tom.", "Tom {}. Esta é a fala neste tom.")
# --- principal ---
# fica no menu até o Esc, para ajustar voz, velocidade e tom em sequência
def configura_voz(config):
    opcoes = [muda_voz, muda_velocidade, muda_tom]
    posicao = 0
    while (posicao := escolhe("Configurar voz.", ["Voz", "Velocidade", "Tom"], posicao)) is not None:
        opcoes[posicao](config)
    sv.tela(1, 1, limpa=True)
if __name__ == "__main__":
    CONFIG = Path(__file__).with_name("config.ini")
    sv.inicia(arq_config=str(CONFIG))
    configura_voz(CONFIG)
    sv.termina()
