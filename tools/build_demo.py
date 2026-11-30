"""Genera demo-animaciones.html: demo de animaciones y gráficos sobre la estructura de la portada.

Toma la cabecera, los íconos y el pie de index.html, y arma las secciones de la demo
con datos de tools/sitio_datos.py. No se enlaza desde el sitio y no se indexa.
"""
import re
import sys
from html import escape as e
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'tools'))
from sitio_datos import SOL, CLIENTES  # noqa: E402


def bloque(html, nombre):
    m = re.search(rf'<!--#{nombre}-->(.*?)<!--/{nombre}-->', html, re.S)
    return m.group(1)


def ev(sol, eid):
    return SOL[sol]['evidencia'][eid]


def main():
    idx = (RAIZ / 'index.html').read_text(encoding='utf-8-sig')
    cabeza = idx[:idx.index('<body>')].replace(
        '<title>Andek Solutions | Eficiencia operacional para instalaciones comerciales</title>',
        '<title>Demo de animaciones | Andek Solutions</title>\n  <meta name="robots" content="noindex">')
    cabeza = cabeza.replace('<link rel="stylesheet" href="/assets/andek.css">',
                            '<link rel="stylesheet" href="/assets/andek.css">\n  <link rel="stylesheet" href="/assets/demo.css">')
    iconos = bloque(idx, 'ICONOS')
    cabecera = bloque(idx, 'CABECERA')
    pie = bloque(idx, 'PIE')

    aero, cnt, bio, ken, gua = (ev('aerofoil', 'calnext'), ev('cnt', 'rewe'), ev('biopipe', 'fugas'),
                                ev('kenfield', 'puertas'), ev('guardian', 'fso'))

    # 1. Hero: foto con el equipo destacado y tarjetas de datos flotantes
    hero = f'''
<section class="hero on-dark dm-hero" id="inicio">
  <svg class="hero-trama" aria-hidden="true"><defs><pattern id="trama" width="240" height="240" patternUnits="userSpaceOnUse"><use href="#i-iso" x="40" y="40" width="160" height="160" fill="#FFFFFF" fill-opacity="0.05"></use></pattern></defs><rect width="100%" height="100%" fill="url(#trama)"></rect></svg>
  <div class="container">
{cabecera}
    <div class="dm-hero-body">
      <div class="dm-hero-texto">
        <p class="label dm-entra" style="--d:0s">Eficiencia operacional</p>
        <h1 class="h-display dm-hero-titulo">
          <span class="dm-entra" style="--d:.15s">Gasta menos.</span>
          <span class="dm-entra" style="--d:.35s">Falla menos.</span>
          <span class="dm-entra" style="--d:.55s">Desperdicia <span class="dm-senal">menos.</span></span>
        </h1>
        <p class="lead dm-entra" style="--d:.8s">Representamos en Chile tecnologías probadas que reducen fallas, mantenimiento y consumo de energía. Se instalan sobre los equipos que ya tienes.</p>
        <div class="dm-entra" style="--d:1s"><a class="btn btn-senal" href="#contacto">Agenda un diagnóstico</a></div>
      </div>
      <div class="dm-hero-visual dm-entra" style="--d:.3s">
        <div class="dm-foto">
          <img src="/assets/img/instalacion-aerofoil.webp" alt="Instalación de un perfil Aerofoil en el borde de una repisa refrigerada" width="900" height="900">
          <svg class="dm-foto-capa" viewBox="0 0 900 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
            <polygon class="dm-resalte" points="536,468 722,512 716,578 528,528" />
            <path class="dm-aire" style="--i:0" d="M560 545 C 556 610, 566 670, 556 760" />
            <path class="dm-aire" style="--i:1" d="M620 560 C 616 625, 626 685, 616 775" />
            <path class="dm-aire" style="--i:2" d="M680 574 C 676 640, 686 700, 676 790" />
            <circle class="dm-pulso" cx="625" cy="523" r="10" />
          </svg>
          <span class="dm-etiqueta-foto">Aerofoil · borde de repisa</span>
        </div>
        <div class="dm-dato dm-dato--a">
          <p class="dm-dato-tit">Consumo del compresor</p>
          <p class="dm-dato-num">−{e(aero['num'])}</p>
          <svg class="dm-mini" viewBox="0 0 120 36" aria-hidden="true"><polyline points="0,6 20,8 40,7 60,18 80,24 100,27 120,28" /></svg>
          <p class="dm-dato-fuente">Fuente: {e(aero['fuente'])}</p>
        </div>
        <div class="dm-dato dm-dato--b">
          <p class="dm-dato-tit">Fallas en congeladores</p>
          <p class="dm-dato-num">−{e(cnt['num'])}</p>
          <div class="dm-mini-barras" aria-hidden="true"><i style="--h:100%"></i><i style="--h:92%"></i><i style="--h:96%"></i><i style="--h:30%"></i><i style="--h:18%"></i><i style="--h:16%"></i></div>
          <p class="dm-dato-fuente">Fuente: {e(cnt['fuente'])}</p>
        </div>
      </div>
    </div>
  </div>
</section>'''

    # 2. Contador grande + grilla de logos
    logos = ''.join(f'<li class="dm-rv" style="--d:{i * .08:.2f}s"><img src="/assets/img/clientes/{f}.png" alt="{e(n)}" loading="lazy"></li>'
                    for i, (n, f) in enumerate(CLIENTES))
    clientes = f'''
<section class="section dm-clientes">
  <div class="container dm-dos">
    <div class="dm-rv">
      <p class="label">Nuestras marcas en el mundo</p>
      <p class="dm-contador"><span data-dm-contar="40000" data-prefijo="+">+40.000</span></p>
      <p class="dm-contador-txt">{e(ken['titulo'])}</p>
      <p class="fuentes">Fuente: {e(ken['fuente'])}</p>
    </div>
    <div>
      <p class="label dm-rv">Clientes de las marcas que representamos</p>
      <ul class="dm-logos">{logos}</ul>
    </div>
  </div>
</section>'''

    # 3. Problema: palabra que se escribe sola + lista con "+"
    problemas = [('Energía que se escapa.', 'Frío que sale del mueble y compresores que trabajan de más.'),
                 ('Fallas que llegan sin aviso.', 'Equipos que se atienden cuando ya pararon la operación.'),
                 ('Producto que se pierde.', 'Temperaturas inestables que terminan en merma.'),
                 ('Horas de equipo.', 'Personal dedicado a apagar incendios en vez de operar.')]
    items = ''.join(f'<li class="dm-rv" style="--d:{.15 + i * .15:.2f}s"><span class="dm-mas" aria-hidden="true">+</span><span><strong>{e(a)}</strong> {e(b)}</span></li>'
                    for i, (a, b) in enumerate(problemas))
    problema = f'''
<section class="section dm-problema">
  <div class="container dm-dos">
    <div class="dm-rv">
      <p class="label">01 · Qué mejoramos</p>
      <h2 class="h1">Donde nadie mide,<br>se pierde <span class="dm-tipeo" data-dm-tipeo="energía|frío|producto|tiempo">energía</span></h2>
      <p class="dm-parrafo">Sin datos de lo que pasa en cada equipo, las pérdidas se esconden a plena vista y las decisiones se toman por intuición.</p>
    </div>
    <ul class="dm-lista-mas">{items}</ul>
  </div>
</section>'''

    # 4. Cómo trabajamos: flujo que se dibuja + pasos con indicador fijo y gráficos
    pasos = [('Diagnóstico', 'Medimos tu operación en terreno.'),
             ('Propuesta', 'Qué tecnología aplica, cuánto cuesta y en cuánto tiempo se paga.'),
             ('Piloto medido', 'La probamos en un local y comparamos contra la línea base.'),
             ('Escalamiento', 'Con resultados validados, la llevamos al resto de la operación.')]
    cajas = ''.join(f'<li style="--i:{i}"><span class="dm-caja">{e(t)}</span><span class="dm-caja-txt">{e(d)}</span></li>' for i, (t, d) in enumerate(pasos))
    indicador = ''.join(f'<li data-paso="{i}"><span class="dm-ind-n">{i + 1}</span>{e(t)}</li>' for i, (t, _) in enumerate(pasos))
    graficos = [
        # Diagnóstico: curva de consumo que se dibuja sobre una línea base
        '''<svg class="dm-graf" viewBox="0 0 420 240" aria-hidden="true">
            <line class="dm-eje" x1="30" y1="200" x2="400" y2="200"/><line class="dm-eje" x1="30" y1="20" x2="30" y2="200"/>
            <line class="dm-base" x1="30" y1="120" x2="400" y2="120"/>
            <polyline class="dm-curva" points="30,150 60,130 90,90 120,110 150,60 180,95 210,70 240,120 270,80 300,55 330,100 360,85 400,95"/>
            <text x="300" y="112" class="dm-graf-txt">consumo esperado</text>
          </svg>''',
        # Propuesta: ahorro acumulado que cruza la inversión
        '''<svg class="dm-graf" viewBox="0 0 420 240" aria-hidden="true">
            <line class="dm-eje" x1="30" y1="200" x2="400" y2="200"/><line class="dm-eje" x1="30" y1="20" x2="30" y2="200"/>
            <line class="dm-base" x1="30" y1="110" x2="400" y2="110"/><text x="36" y="102" class="dm-graf-txt">inversión</text>
            <polyline class="dm-curva" points="30,200 100,180 170,150 240,112 310,72 400,30"/>
            <circle class="dm-cruce" cx="238" cy="110" r="7"/><text x="250" y="138" class="dm-graf-txt">retorno</text>
          </svg>''',
        # Piloto: barras línea base vs. con la tecnología
        '''<div class="dm-barras-comp" aria-hidden="true">
            <div><i style="--h:88%"></i><span>Línea base</span></div>
            <div><i class="dm-senal-bg" style="--h:52%"></i><span>Con la tecnología</span></div>
          </div>''',
        # Escalamiento: locales que se van encendiendo
        '<div class="dm-locales" aria-hidden="true">' + ''.join(f'<i style="--i:{i}"></i>' for i in range(40)) + '</div>',
    ]
    panel_pasos = ''.join(f'''
    <article class="dm-paso{" dm-paso--claro" if i % 2 else ""}" data-paso="{i}">
      <div class="container dm-dos">
        <div class="dm-rv">
          <p class="label">Paso {i + 1:02d}</p>
          <h3 class="dm-paso-tit">{e(t)}</h3>
          <p class="dm-parrafo">{e(d)}</p>
        </div>
        <div class="dm-rv dm-paso-graf" style="--d:.15s">{graficos[i]}<p class="dm-nota">Esquema ilustrativo</p></div>
      </div>
    </article>''' for i, (t, d) in enumerate(pasos))
    como = f'''
<section class="dm-como on-dark">
  <div class="container dm-como-cab">
    <p class="label dm-rv">03 · Cómo trabajamos</p>
    <h2 class="h1 dm-rv">Probamos en un local, medimos y recién entonces escalamos.</h2>
    <ol class="dm-flujo">{cajas}</ol>
  </div>
</section>
<div class="dm-pasos">
<nav class="dm-indicador" aria-label="Pasos"><ol>{indicador}</ol></nav>{panel_pasos}
</div>'''

    # 5. Resultados con barras que crecen
    barras = [(cnt, 83, 'CNT Technology', 'menos fallas en congeladores'),
              (bio, 93, 'BioPipe', 'menos fugas de agua'),
              (gua, 36, 'Guardian Controls', 'de ahorro en motores de evaporador')]
    cols = ''.join(f'''<div class="dm-res-col" style="--h:{v}%;--d:{i * .2:.1f}s">
          <span class="dm-res-num" data-dm-contar="{v}" data-sufijo=" %">{v} %</span>
          <div class="dm-res-barra"><i></i></div>
          <span class="dm-res-marca">{e(m)}</span><span class="dm-res-txt">{e(t)}</span>
        </div>''' for i, (c, v, m, t) in enumerate(barras))
    fuentes = ' · '.join(e(c['fuente']) for c, *_ in barras)
    resultados = f'''
<section class="section dm-res on-dark">
  <div class="container dm-dos">
    <div class="dm-res-card dm-rv">
      <p class="dm-res-cab">Resultados medidos</p>
      <div class="dm-res-cols">{cols}</div>
    </div>
    <div class="dm-rv" style="--d:.2s">
      <p class="label">05 · Casos de éxito</p>
      <h2 class="h1">Resultados de nuestras marcas en operaciones reales.</h2>
      <p class="dm-parrafo">Cada cifra viene de un caso documentado por el fabricante o por un tercero independiente. En Chile partimos con un piloto medido antes de escalar.</p>
      <p class="fuentes">Fuentes: {fuentes}</p>
      <a class="link-flecha" href="/#casos">Ver casos de éxito →</a>
    </div>
  </div>
</section>'''

    # 6. Diagrama de producto con líneas que se dibujan
    feats = [('Sin obras', 'Se instala en el borde de la repisa, sin cortes de operación.', 'tl'),
             ('Menos consumo', f"−{aero['num']} en el compresor (CalNEXT, 2024).", 'tr'),
             ('Producto más estable', 'Temperatura pareja en las horas de más tráfico.', 'bl'),
             ('Sin mantención', 'Vida útil de más de 10 años.', 'br')]
    fhtml = ''.join(f'<div class="dm-feat dm-feat--{p}" style="--d:{.4 + i * .2:.1f}s"><strong>{e(t)}</strong><span>{e(d)}</span></div>' for i, (t, d, p) in enumerate(feats))
    diagrama = f'''
<section class="section dm-diagrama">
  <div class="container">
    <div class="dm-centro-txt dm-rv">
      <p class="label">Ficha de producto</p>
      <h2 class="h1">Aerofoil</h2>
      <p class="dm-parrafo">Perfiles que ordenan la cortina de aire frío de las góndolas abiertas.</p>
    </div>
    <div class="dm-diag" data-dm-diag>
      <svg class="dm-diag-lineas" viewBox="0 0 1000 520" preserveAspectRatio="none" aria-hidden="true">
        <polyline points="245,53 330,53 408,154" /><polyline points="755,53 670,53 592,154" />
        <polyline points="245,438 330,438 408,366" /><polyline points="755,438 670,438 592,366" />
        <circle cx="408" cy="154" r="5"/><circle cx="592" cy="154" r="5"/><circle cx="408" cy="366" r="5"/><circle cx="592" cy="366" r="5"/>
      </svg>
      <div class="dm-diag-foto"><img src="/assets/img/fichas/aerofoil.webp" alt="Góndola con perfiles Aerofoil" loading="lazy"></div>
      {fhtml}
    </div>
  </div>
</section>'''

    aviso = '<p class="dm-aviso">Demo de animaciones · no publicada</p>'
    html = (f'{cabeza}<body>\n{iconos}\n{hero}\n<main>{clientes}{problema}{como}{resultados}{diagrama}\n</main>\n'
            f'{pie}\n{aviso}\n<script src="/assets/andek.js"></script>\n<script src="/assets/demo.js"></script>\n</body>\n</html>\n')
    (RAIZ / 'demo-animaciones.html').write_text(html, encoding='utf-8')
    print('demo-animaciones.html')


if __name__ == '__main__':
    main()
