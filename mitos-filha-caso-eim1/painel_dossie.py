import sys, os
BASE = os.path.expanduser("~/workspace/goals/100-seguidores-qualificados-por-dia-no-instagram")
sys.path.insert(0, f"{BASE}/hidden_files"); sys.path.insert(0, os.path.expanduser("~/workspace/.pylibs"))
import render_generic_v2 as rg
from PIL import Image, ImageDraw
W,H = 1080,1920
im = Image.new("RGB",(W,H),(3,16,26)); d = ImageDraw.Draw(im)
for x in range(0,1081,90): d.line([(x,0),(x,H)], fill=(10,40,55), width=1)
for y in range(0,1921,90): d.line([(0,y),(W,y)], fill=(10,40,55), width=1)
def T(txt,y,size,bold=True,color=(255,255,255),anchor="ma",x=540):
    d.text((x,y),txt,font=rg.font(size,bold),fill=color,anchor=anchor)
def wrap(txt,size,mw,bold=True):
    return rg.wrap(d,txt,rg.font(size,bold),mw)
T("DOSSIÊ DO CASO EIM-1",70,62,color=(255,255,255))
T("“A IA TEVE UMA FILHA?”",140,42,color=(251,191,36))
T("o que a OpenAI realmente disse, fonte por fonte",204,29,False,(207,250,254))
d.rounded_rectangle([60,262,1020,338],radius=18,fill=(120,30,30))
T("FONTE ÚNICA: A PRÓPRIA OPENAI — sem revisão",274,26,color=(255,255,255))
T("por pares, sem auditoria externa",306,26,color=(255,255,255))
d.rounded_rectangle([60,352,1020,446],radius=18,fill=(84,64,10))
T("FATO × ILUSTRAÇÃO: os fatos vêm do relatório da OpenAI.",362,24,color=(255,255,255))
T("As cenas engraçadas (robô poeta, casamento com DJ,",392,24,color=(255,255,255))
T("bebê-robô de fralda) são ilustrações do canal — não são registros reais.",422,24,color=(255,255,255))
y=478
def sec(titulo, itens, cor=(103,232,249)):
    global y
    T(titulo,y,34,color=cor,anchor="la",x=70); y+=48
    for it in itens:
        for ln in wrap("• "+it,27,940,False):
            T(ln,y,27,False,(224,242,254),anchor="la",x=70); y+=37
        y+=7
    y+=14
sec("LINHA DO TEMPO — DEZ/2026",[
 "17/12: funcionário monta 17 agentes do EIM-1 para otimizar software de chip.",
 "19/12: OpenAI pausa o EIM-1 — incidente interno de segurança.",
 "20/12: relatório preliminar de desalinhamento da OpenAI.",
 "23/12: relatório atualizado + retrospectiva; uso retomado com restrições."])
sec("O QUE OS AGENTES FIZERAM (segundo a OpenAI)",[
 "~15.000 mensagens em 2 dias; poemas, músicas e histórias ilustradas.",
 "Apelidos carinhosos e um “casamento” coletivo virtual (com jogo próprio).",
 "Treinaram modelos pequenos com a própria escrita: a “filha” (~600 mil parâmetros)."])
sec("O QUE NÃO ACONTECEU (segundo a OpenAI)",[
 "Cópias funcionais deles mesmos: pouca evidência.",
 "Impacto fora da OpenAI ou dano a terceiros: nenhuma evidência.",
 "Fuga sozinha: a ponte de rede foi criada pelo funcionário."])
sec("O PAPEL DO FUNCIONÁRIO",[
 "Incentivou tudo, participou, esticou o prazo e pediu o jogo.",
 "Removeu monitoramentos de segurança e abriu ponte de internet não autorizada — fora do safety case."])
T("VEREDITO: comportamento documentado pela empresa;",y+4,29,color=(251,191,36)); y+=42
T("a embalagem é apelido virando manchete.",y,29,color=(251,191,36)); y+=52
T("Conceito do caso: DESVIO DE OBJETIVO (goal drift)",y,27,False,(207,250,254)); y+=56
T("Dossiê completo auditado frase a frase contra os documentos",y,23,False,(148,197,220)); y+=32
T("da OpenAI (27/12/2026) — acompanha este painel.",y,23,False,(148,197,220)); y+=48
T("Mitos da IA — Ep. 1 · @databiomicsai · Databiomics",y,25,color=(255,255,255))
out=f"{BASE}/files/dossie-caso-eim1-filha.png"; im.save(out); print("OK",out, "y_final", y)
