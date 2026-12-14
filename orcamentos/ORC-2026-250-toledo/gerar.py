import sys
from playwright.sync_api import sync_playwright
from pathlib import Path
D = Path(__file__).parent

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#0d0f14;--surface:#141720;--surface2:#181c2a;--border:#22263a;--accent:#f0c040;--accent2:#4f8ef7;--text:#e8eaf2;--muted:#6b7099}
html,body{width:210mm;height:297mm;background:var(--bg);color:var(--text);font-family:'DM Mono',monospace;font-size:9.5px}
.page{width:210mm;height:297mm;padding:14mm 14mm 8mm;display:flex;flex-direction:column;gap:5mm}
.logo{font-family:'Syne';font-weight:800;font-size:34px;letter-spacing:-1px}
.logo span{color:var(--accent)}
header{display:flex;justify-content:space-between;align-items:flex-start}
.meta{text-align:right;line-height:1.7;color:var(--muted)}
.meta b{color:var(--text);font-weight:500}
.badge{display:inline-block;background:var(--accent);color:#0d0f14;font-family:'Syne';font-weight:700;padding:2px 8px;border-radius:3px;margin-bottom:4px}
.rule{height:1px;background:var(--border)}
.lbl{font-size:8px;text-transform:uppercase;letter-spacing:1.5px;color:var(--muted);margin-bottom:3px}
.proj{display:grid;grid-template-columns:repeat(6,1fr);gap:8px}
.proj div div:last-child{font-size:9.5px;line-height:1.4}
h2{font-family:'Syne';font-size:13px;margin-bottom:6px}
p{line-height:1.6;color:#c4c8dc;margin-bottom:5px}
.grid{flex:1;display:grid;grid-template-columns:1fr 1.5fr;gap:5mm}
.card{background:var(--surface);border:1px solid var(--border);border-radius:6px;display:flex;flex-direction:column;overflow:hidden}
.card .hd{background:var(--surface2);padding:9px 12px;font-family:'Syne';font-weight:700;font-size:11px;border-bottom:1px solid var(--border)}
.card .bd{padding:10px 12px;flex:1}
.row{display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px dashed var(--border)}
.card .ft{padding:10px 12px;border-top:1px solid var(--border);display:flex;justify-content:space-between;align-items:center;font-family:'Syne';font-weight:700;font-size:14px}
.blue{color:var(--accent2)}
.tags{display:flex;flex-wrap:wrap;gap:5px;margin:4px 0 10px}
.tag{border:1px solid var(--border);background:var(--surface2);padding:3px 7px;border-radius:12px;font-size:8.5px}
.total{background:var(--accent);color:#0d0f14;border-radius:6px;padding:12px 16px;display:flex;justify-content:space-between;align-items:center}
.total .t1{font-family:'Syne';font-weight:700;font-size:13px}
.total .t2{font-family:'Syne';font-weight:800;font-size:24px}
.sign{background:#fff;color:#111;border-radius:6px;height:62mm;padding:10mm 10mm 8mm;display:grid;grid-template-columns:1fr 1fr;gap:12mm}
.sign .lbl{color:#888}
.sign .nm{font-family:'Syne';font-weight:700;font-size:12px;margin-bottom:2px}
.sign>div{display:flex;flex-direction:column}
.sign .line{border-top:1px solid #333;margin-top:auto;padding-top:3px;font-size:8px;color:#666}
.chk{list-style:none;margin:4px 0 6px}.chk li{padding:5px 0 5px 20px;position:relative;border-bottom:1px dashed var(--border);font-size:10px}.chk li:before{content:"\\2713";position:absolute;left:2px;color:#2f9e5b;font-weight:700}
footer{display:flex;justify-content:space-between;color:var(--muted);font-size:8px}
"""

def tags(lst): return '<div class="tags">'+''.join(f'<span class="tag">{t}</span>' for t in lst)+'</div>'

EQUIPE=["Direção","Supervisão de IA","Motion designer","Editor / finalizador","Locutor profissional"]
SERV=["Animação IA das 8 imagens","Recomposição vertical 9:16","Letreiros animados","Legendas (H e V)","Trilha licenciada","Estúdio de áudio e mixagem","Spot de rádio 30\"","Assinatura Prefeitura","2 rodadas de ajuste"]
TAXA=["CONDECINE / registro ANCINE"]

CLARO = """
:root{--bg:#ffffff;--surface:#f7f8fb;--surface2:#eef0f6;--border:#dde1ea;--accent:#f0c040;--accent2:#2f6fe0;--text:#14161f;--muted:#6b7090}
p{color:#3a3e52}
.sign{border:1px solid var(--border)}
"""
def page(fechada, claro=False):
    head=f"""
<header><div class="logo">PIX<span>2</span> <small style="font-size:20px;font-weight:700;letter-spacing:2px">FILMS</small></div>
<div class="meta"><div class="badge">ORC-2026-250</div><br>Direção <b>Murillo Ribeiro</b><br>Cliente <b>Prefeitura de Toledo</b><br>Agência <b>VIVAS Comunicação</b><br>Data <b>14/12/2026</b></div></header>
<div class="rule"></div>
<div class="proj">
<div><div class="lbl">Projeto</div><div>Réveillon 2027</div></div>
<div><div class="lbl">Captação</div><div>Sem captação · animação IA + motion</div></div>
<div><div class="lbl">Formatos</div><div>Filme 15" 16:9 e 9:16 c/ legenda · Spot 30"</div></div>
<div><div class="lbl">Praça</div><div>Toledo/PR</div></div>
<div><div class="lbl">Veiculação</div><div>1 mês</div></div>
<div><div class="lbl">Mídias</div><div>Todas as mídias</div></div>
</div>
<div><h2>Escopo de trabalho</h2>
<p>Produção de filme de 15" a partir das imagens fornecidas pela agência, animadas com inteligência artificial e motion design: movimentos de câmera, fogos, público e letreiros luminosos conforme roteiro. Recomposição das imagens para o formato vertical, legendas, locução, trilha e assinatura com logo da Prefeitura.</p>
<p>Produção de spot de rádio de 30" com a mesma locução e trilha. Animação realizada via Seedance 2.5, com créditos de geração e CONDECINE inclusos no valor.</p></div>"""
    if fechada:
        INC=["CONDECINE incluso (registro ANCINE para veiculação em TV)","Créditos de animação IA inclusos","Animação das imagens via Seedance 2.5","Motion design e letreiros animados","Locução profissional (filme + spot)","Trilha licenciada","Legendas e versões horizontal 16:9 e vertical 9:16","Spot de rádio 30\"","2 rodadas de ajuste"]
        mid=f"""<div class="card" style="flex:1"><div class="hd">O que está incluído</div><div class="bd">
<div class="lbl">Incluso no valor</div><ul class="chk">{''.join(f'<li>{i}</li>' for i in INC)}</ul>
<div class="lbl" style="margin-top:8px">Equipe técnica</div>{tags(EQUIPE)}</div></div>"""
    else:
        mid=f"""<div class="grid">
<div class="card"><div class="hd">Taxas e registros</div><div class="bd">
<div class="row"><span>CONDECINE (filme 15")</span><span>R$ 3.500</span></div>
<div class="row"><span>Registro ANCINE (CRT)</span><span>incluso</span></div>
<div class="row"><span>Spot de rádio</span><span>isento</span></div></div>
<div class="ft"><span>Subtotal</span><span class="blue">R$ 3.500</span></div></div>
<div class="card"><div class="hd">Pacote PIX2 FILMS</div><div class="bd">
<div class="lbl">Equipe</div>{tags(EQUIPE)}
<div class="lbl">Estrutura &amp; serviços</div>{tags(SERV)}</div>
<div class="ft"><span>Pacote</span><span>R$ 34.500</span></div></div></div>"""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
<style>{CSS}{CLARO if claro else ""}</style></head><body><div class="page">{head}{mid}
<div class="total"><span class="t1">Valor final</span><span class="t2">R$ 38.000,00</span></div>
<div class="sign"><div><div class="lbl">Responsável</div><div class="nm">Murillo Ribeiro</div><div style="font-size:9px;color:#666">Direção</div><div class="line">Assinatura</div></div>
<div><div class="lbl">Empresa</div><div class="nm">PIX2 FILMS</div><div style="font-size:9px;color:#666">PIX2 Produção de Conteúdo LTDA<br>CNPJ 20.067.159/0001-30</div><div class="line">Assinatura / carimbo</div></div></div>
<footer><span>PIX2 FILMS · PIX2 Produção de Conteúdo LTDA · CNPJ 20.067.159/0001-30</span><span>Campina Grande do Sul/PR · ORC-2026-250 · 14/12/2026</span></footer>
</div></body></html>"""

with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    for nome,f,c in [("ORC-2026-250-proposta-FECHADA-CLARO",True,True)]:
        h=D/f"{nome}.html"; h.write_text(page(f,c))
        pg=b.new_page(viewport={"width":794,"height":1123})
        pg.goto(f"file://{h}",wait_until="networkidle",timeout=15000); pg.wait_for_timeout(1500)
        pg.pdf(path=str(D/f"{nome}.pdf"),format="A4",margin={"top":"0","bottom":"0","left":"0","right":"0"},print_background=True,prefer_css_page_size=True)
        pg.screenshot(path=f"/tmp/claude-0/s/355740449046/scratchpad/{nome}.png",full_page=True)
    b.close()
