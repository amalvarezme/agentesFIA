#!/usr/bin/env python3
"""Genera index.html: python3 scripts/build_deck.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CICLO = (ROOT / "scripts/partials/ciclo.svg").read_text()
ABBR = {
    "IA": "Inteligencia Artificial",
    "FIA": "Facultad de Ingeniería y Arquitectura",
    "UNAL": "Universidad Nacional de Colombia",
    "LIA": "Laboratorio de Inteligencia Artificial",
    "API": "Application Programming Interface (interfaz de programación)",
    "PDF": "Portable Document Format",
    "DORA": "DevOps Research and Assessment",
    "METR": "Model Evaluation and Threat Research",
    "TDR": "Términos de referencia",
}


def ab(t):
    """[IA] -> <abbr>."""
    return re.sub(r"\[([A-Z]+)\]", lambda m: f'<abbr title="{ABBR[m[1]]}">{m[1]}</abbr>', t)


def box(kind, title, text="", cls=""):
    small = f"<small>{text}</small>" if text else ""
    return f'<div class="box is-{kind} {cls}"><b>{title}</b>{small}</div>'


def text(kicker, title, items):
    lis = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in items)
    return f'<div class="slide-content"><p class="slide-kicker">{kicker}</p><h2>{title}</h2><ul class="slide-list">{lis}</ul></div>'


SLIDES = []


def add(mod, tone, html, cls=""):
    SLIDES.append(ab(f'<article class="slide {cls}" data-deck="fia" data-module="{mod}" data-tone="{tone}">{html}</article>'))


def two(mod, tone, kicker, title, items, figure, cls="", caption=""):
    cap = f'<figcaption class="fig-caption">{caption}</figcaption>' if caption else ""
    add(mod, tone, text(kicker, title, items) + f'<figure class="slide-figure">{figure}{cap}</figure>', cls)


def board(mod, tone, kicker, title, lead, dg):
    add(mod, tone, f'<div class="slide-content"><p class="slide-kicker">{kicker}</p><h2>{title}</h2><p class="lead">{lead}</p><div class="dg">{dg}</div></div>', "is-board")


def shot(name, w, h, alt, cls=""):
    src = f"assets/images/{name}.webp"
    return f'<a class="shot {cls}" href="{src}" target="_blank" rel="noopener" title="Abrir la captura en tamaño completo"><img data-src="{src}" width="{w}" height="{h}" decoding="async" alt="{alt}"></a>'


LEGEND = '<div class="dg-legend"><span style="--c:#66862e">El agente ejecuta</span><span style="--c:#a8781a">Una persona decide</span></div>'


def lanes(steps):
    lis = ""
    for i, (who, title, detail) in enumerate(steps, 1):
        k = "exec" if who == "A" else "hum"
        lis += f'<li class="is-{k}" style="--r:{i}"><span class="num">{i}</span><div class="box"><b>{title}</b><small>{detail}</small></div></li>'
    return f'<div class="dg">{LEGEND}<ol class="lanes">{lis}</ol></div>'


# ---------------------------------------------------------------- Portada
add("cover", "cyan", """
<div class="cover-content">
  <p class="cover-project">Agentes de [IA] para el soporte administrativo y la investigación en la Facultad de Ingeniería y Arquitectura</p>
  <div class="cover-logos">
    <img class="cover-logo" src="assets/images/escudo_unal.png" alt="Universidad Nacional de Colombia">
    <img class="cover-logo" src="assets/images/logo_labIA.png" alt="Laboratorio de Inteligencia Artificial UNAL">
  </div>
  <a class="cover-link" href="https://lia.manizales.unal.edu.co/" target="_blank" rel="noopener">lia.manizales.unal.edu.co</a>
  <div class="cover-team">
    <p class="cover-team-title">Autor</p>
    <ul class="cover-team-list is-single">
      <li class="cover-member">
        <span class="cover-member-name">Prof. Andrés Marino Álvarez Meza</span>
        <span class="cover-member-role">Profesor Asociado, Facultad de Ingeniería y Arquitectura. Director del LIA-UNAL</span>
        <span class="cover-member-degree">Ph.D. en Ingeniería</span>
      </li>
    </ul>
  </div>
  <p class="cover-meta"><span>Universidad Nacional de Colombia sede Manizales</span><span class="cover-year">2026</span></p>
</div>""", "is-cover is-active")

# ---------------------------------------------------------------- 1. Chat y agentes
two(0, "blue", "1 &middot; Chat y agentes", "El chat responde. El agente hace la tarea.", [
    ("El chat entrega texto.", "Alguien lo copia, lo corrige y lo lleva al correo, al formato o al sistema que corresponda."),
    ("El agente usa herramientas.", "Lee el correo, consulta Hermes, llena el formato y comprueba el resultado <cite>(Yao et al., 2022)</cite>."),
    ("Cambia quién hace los pasos intermedios.", "Con un chat los hace la persona; con un agente, la persona revisa lo que ya está hecho."),
    ("También cambia el riesgo.", "Un texto equivocado se descarta, mientras que un correo mal enviado no se recoge. De ahí los puntos de aprobación."),
], """<div class="dg">
  <p class="dg-title">La misma solicitud: «prepara el acta del comité»</p>
  <div class="vs">
    <div><h3>Chat</h3>
      <div class="box is-sys"><b>Pregunta</b><small>la persona pega sus notas</small></div><div class="down">▼</div>
      <div class="box is-sys"><b>Texto</b><small>un borrador en la ventana</small></div><div class="down">▼</div>
      <div class="box is-hum"><b>La persona sigue sola</b><small>copia, da formato, adjunta y envía</small></div>
    </div>
    <div><h3>Agente</h3>
      <div class="box is-exec"><b>Reúne</b><small>notas, agenda y acta anterior</small></div><div class="down">▼</div>
      <div class="box is-exec"><b>Redacta</b><small>sobre la plantilla de la Facultad</small></div><div class="down">▼</div>
      <div class="box is-hum"><b>La persona aprueba</b><small>corrige o devuelve</small></div><div class="down">▼</div>
      <div class="box is-exec"><b>Envía y archiva</b><small>y deja registro de lo que hizo</small></div>
    </div>
  </div></div>""")

two(0, "blue", "1 &middot; Chat y agentes", "Qué tiene un agente por dentro", [
    ("El modelo decide el siguiente paso.", "Lee el objetivo, elige una herramienta y mira qué devolvió antes de continuar."),
    ("Sin herramientas no pasa de ser un chat.", "Los permisos se conceden uno a uno: leer el correo no implica poder enviarlo."),
    ("Las reglas se escriben una vez.", "Plantillas, plazos y criterios de la Facultad quedan en archivos que el agente consulta en cada tarea."),
    ("Se detiene cuando corresponde.", "Un agente puede pausar en un punto de control, o al encontrar un obstáculo, y esperar a una persona <cite>(Anthropic, 2024)</cite>."),
], '<div class="dg"><div class="parts">'
   + box("sys", "Modelo de lenguaje", "interpreta el objetivo y decide el siguiente paso", "core")
   + box("exec", "Herramientas", "correo, calendario, Drive, Hermes, navegador")
   + box("exec", "Memoria", "decisiones, versiones y casos anteriores")
   + box("exec", "Reglas y plantillas", "formatos, normas y plazos de la Facultad")
   + box("exec", "Registro", "qué consultó, qué cambió y cuándo")
   + box("hum", "Punto de control humano", "antes de firmar, enviar, pagar o radicar", "core gatebar")
   + "</div></div>")

# ---------------------------------------------------------------- 2. IA en el software
two(1, "green", "2 &middot; La IA en el software", "Lo que el desarrollo de software ya aprendió", [
    ("La [IA] entró en todas las etapas.", "Los modelos de lenguaje apoyan requisitos, diseño, código, pruebas y mantenimiento <cite>(Hou et al., 2024)</cite>."),
    ("El trabajo difícil cambió de lugar.", "Escribir toma menos tiempo; definir bien el encargo y verificar el resultado toma más."),
    ("El contexto pasó a ser un activo.", "Los equipos guardan reglas y memoria del proyecto para que el agente no empiece de cero."),
    ("Un trámite tiene la misma forma.", "Hay una solicitud, unas reglas, un documento y una firma; por eso el método se puede trasladar a la Facultad."),
], CICLO + '<div class="mobile-alt"><div class="dg"><div class="dg-legend"><span style="--c:#66862e">IA ejecuta</span><span style="--c:#a8781a">Persona decide</span><span style="--c:#4e93b0">Revisión conjunta</span></div>'
   + box("hum", "1. Intención", "qué y para quién") + box("sys", "2. Diseño", "la IA propone, la persona elige") + box("exec", "3. Construcción", "código y pruebas")
   + box("sys", "4. Verificación", "revisar los cambios") + box("hum", "5. Entrega", "aprobar y publicar") + box("exec", "6. Exploración", "lee lo que existe y vuelve a empezar") + "</div></div>")


def row(name, s, *segs):
    return f'<span>{name}</span><div style="--s:{s}">' + "".join(f'<div class="box is-{k}">{t}</div>' for k, t in segs) + "</div>"


two(1, "yellow", "2 &middot; La IA en el software", "Qué hace la [IA] y qué decide la persona", [
    ("El agente carga con el volumen.", "Explora, redacta, prueba y documenta."),
    ("La persona conserva el criterio.", "Define qué se necesita, elige entre opciones y acepta o rechaza el resultado."),
    ("La proporción depende de la etapa.", "Al explorar, casi todo lo hace el agente. Al entregar ocurre lo contrario."),
    ("Algunas puertas no se abren solas.", "Publicar, borrar o comprometer recursos exige una aprobación explícita."),
], '<div class="dg"><p class="dg-title">Reparto por etapa</p>' + LEGEND + '<div class="split">'
   + row("Requisitos", "3fr 7fr", ("exec", "pregunta"), ("hum", "prioriza y decide el alcance"))
   + row("Explorar", "7fr 3fr", ("exec", "lee, resume y encuentra"), ("hum", "orienta"))
   + row("Diseñar", "4fr 6fr", ("exec", "propone opciones"), ("hum", "elige con sus razones"))
   + row("Construir", "7fr 3fr", ("exec", "redacta código y pruebas"), ("hum", "acompaña"))
   + row("Verificar", "4fr 6fr", ("exec", "primera pasada"), ("hum", "lee los cambios y valida"))
   + row("Entregar", "3fr 7fr", ("exec", "prepara"), ("hum", "aprueba y responde"))
   + '</div><div class="box is-hum gatebar" style="text-align:center"><b>Puertas humanas: aprobar, publicar, borrar, pagar</b></div><p class="dg-note">Esquema cualitativo; el ancho de las barras no representa una medición.</p></div>')

two(1, "orange", "2 &middot; La IA en el software", "La evidencia: ayuda, y no siempre", [
    ("Hay mejoras medidas.", "En un ensayo con 96 ingenieros de Google, la [IA] redujo cerca de 21 % el tiempo de la tarea, con un intervalo de confianza amplio <cite>(Paradis et al., 2024)</cite>."),
    ("También hay retrocesos.", "Dieciséis desarrolladores expertos tardaron 19 % más en repositorios que ya conocían <cite>(Becker et al., 2025)</cite>."),
    ("La impresión engaña.", "Al terminar, ese mismo grupo creía haber ganado 20 % de tiempo."),
    ("La lección para la Facultad es medir.", "Conviene registrar cuánto tarda hoy cada trámite antes de automatizarlo."),
], """<div class="dg"><p class="dg-title">Dos ensayos controlados en software</p>
  <div class="stats">
    <div class="stat"><strong>−21 %</strong>tiempo por tarea<small>Google, 96 ingenieros</small></div>
    <div class="stat" style="--sc:#a3344f"><strong>+19 %</strong>tiempo por tarea<small>METR, 16 expertos, 246 tareas</small></div>
  </div>
  <p class="dg-title">Expectativa y medición en el ensayo de METR</p>
  <div class="stats">
    <div class="stat" style="--sc:#7a5000"><strong>−20 %</strong>lo que creyeron<small>estimación al terminar</small></div>
    <div class="stat" style="--sc:#a3344f"><strong>+19 %</strong>lo que ocurrió<small>tiempo cronometrado</small></div>
  </div>
  <p class="dg-note">Un signo negativo indica menos tiempo. Los dos estudios usan tareas y participantes distintos.</p></div>""")

# ---------------------------------------------------------------- 3. Marcas y modelos


def table(caption, head, rows, size="clamp(0.82rem,min(1.22vw,2.3vh),1.7rem)"):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f'<td data-label="{h}">{c}</td>' for h, c in zip(head, r)) + "</tr>" for r in rows)
    return f'<div class="data-table-wrapper"><table class="data-table" style="font-size:{size}"><caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


two(2, "purple", "3 &middot; Marcas y modelos", "Marca, modelo y agente son cosas distintas", [
    ("La marca es la empresa.", "Anthropic, OpenAI y Google venden el acceso a sus modelos."),
    ("El modelo es el motor.", "Cada empresa ofrece uno mayor, para tareas difíciles, y otro ligero, para clasificar o extraer datos en volumen."),
    ("El agente es el vehículo.", "Claude Code, Codex o Antigravity le dan al modelo archivos, herramientas y permisos."),
    ("Algunos modelos se pueden instalar.", "Qwen, DeepSeek y Kimi publican versiones con pesos abiertos, útiles cuando los datos no deben salir de la Universidad. La licencia cambia con cada versión."),
], table("Quién es quién, diciembre de 2026", ["Marca", "Familia de modelos", "Chat", "Agente"], [
    ("<strong>Anthropic</strong>", "Claude Fable, Opus, Sonnet y Haiku", "Claude", "Claude Code"),
    ("<strong>OpenAI</strong>", "GPT-6 Astra, Sol, Terra y Luna", "ChatGPT", "Codex"),
    ("<strong>Google</strong>", "Gemini 4 y Gemini 3 (Flash)", "Gemini", "Antigravity"),
    ("<strong>Alibaba</strong>", "Qwen3.8 Max y Flash", "Qwen", "Qwen Code"),
    ("<strong>DeepSeek</strong>", "V4 Pro y V4.1 Flash", "DeepSeek", "OpenCode o Pi, de terceros"),
]))

two(2, "purple", "3 &middot; Marcas y modelos", "El modelo se elige por tarea", [
    ("La diferencia de precio es grande.", "En OpenAI, el modelo mayor cuesta 80 veces lo que el ligero por cada token de entrada."),
    ("Casi todo trámite empieza con algo sencillo.", "Clasificar un correo o extraer un número de radicado es trabajo para un modelo ligero."),
    ("El modelo mayor se reserva para lo delicado.", "Un concepto jurídico o la formulación de un proyecto justifican el costo."),
    ("El proveedor debe poder cambiarse.", "Los precios y las versiones se mueven cada pocos meses; las reglas y plantillas de la Facultad permanecen."),
], table("Dólares por millón de tokens (entrada / salida). Tarifas oficiales de [API] consultadas el 16 de diciembre de 2026. El de Claude Haiku 5.5 es el precio mínimo publicado", ["Marca", "Modelo mayor", "Precio", "Modelo ligero", "Precio"], [
    ("<strong>Anthropic</strong>", "Claude Fable 5.2", "$8 / $40", "Claude Haiku 5.5", "$0,10 / $0,50"),
    ("<strong>OpenAI</strong>", "GPT-6.3 Astra", "$8 / $40", "GPT-6 Luna", "$0,10 / $0,50"),
    ("<strong>Google</strong>", "Gemini 4 Carbon", "$4 / $20", "Gemini 3.5 Flash-Lite", "$0,30 / $2,50"),
    ("<strong>Alibaba</strong>", "Qwen3.8-Max", "$2 / $6", "Qwen3.8-Flash", "$0,15 / $0,47"),
    ("<strong>DeepSeek</strong>", "V4 Pro (hora pico)", "$1,32 / $3,96", "V4.1 Flash (hora pico)", "$0,30 / $1,20"),
]))

# ---------------------------------------------------------------- 4. Soporte Administrativo FIA
K4 = "4 &middot; Soporte Administrativo FIA"
A_ITEMS = [("Gestión de convocatorias", "términos, postulaciones y resultados"), ("Actas y resoluciones", "del comité al documento firmado"),
           ("Asesoría jurídica", "consultas, conceptos y respuestas"), ("Financiero y logístico", "compras, viajes y eventos"),
           ("Proyectos especiales", "hitos, responsables y avances")]
I_ITEMS = [("Rastreo de convocatorias", "qué se abre y qué tanto encaja"), ("Formulación guiada por agentes", "de la idea al documento"),
           ("Banco de proyectos", "qué ha hecho ya la Facultad"), ("Ejecución y seguimiento con agentes", "informes, productos y plazos")]
board(3, "red", K4, "La propuesta: agentes que preparan, personas que deciden",
      "Dos frentes de trabajo comparten las mismas herramientas y una misma regla: nada sale de la Facultad sin la aprobación de un responsable.",
      box("sys", "Entradas", "correo institucional, Hermes, formularios, Drive y calendario", "band")
      + '<div class="fronts"><div class="front"><h3>Administrativo [FIA]</h3><div>'
      + "".join(box("exec", t, d, "span" if i == 4 else "") for i, (t, d) in enumerate(A_ITEMS))
      + '</div></div><div class="front"><h3>Investigación y extensión: apoyo a docentes</h3><div>' + "".join(box("exec", t, d) for t, d in I_ITEMS)
      + "</div></div></div>" + box("hum", "Control humano", "un responsable con nombre propio aprueba, corrige o devuelve", "band gatebar")
      + box("sys", "Salidas", "documento firmado, correo enviado, Hermes actualizado y registro de cada paso", "band"))

board(3, "red", K4, "Un mismo recorrido para todos los trámites",
      "La persona interviene una vez que el borrador existe y antes de que produzca efectos. Lo que cambia entre temas son las fuentes, la plantilla y quién aprueba.",
      LEGEND + '<div class="steps" style="--n:6">'
      + box("sys", "1. Llega", "una solicitud por correo, formulario o Hermes") + box("exec", "2. Clasifica", "identifica el tipo de trámite, el plazo y lo que falta")
      + box("exec", "3. Prepara", "redacta sobre la plantilla y cita sus fuentes") + box("hum", "4. Revisa", "aprueba, corrige o rechaza con un motivo", "gatebar")
      + box("exec", "5. Ejecuta", "solo la acción aprobada, con esos datos") + box("sys", "6. Registra", "quién aprobó, qué versión y cuándo")
      + '</div><p class="dg-note">Si la persona corrige, el trámite vuelve al paso 3 y la corrección queda como regla para los casos siguientes.</p>'
      + '<div class="fronts is-even">' + box("exec", "El agente puede hacerlo solo", "leer, buscar, comparar, resumir, redactar borradores, calcular plazos y avisar")
      + box("hum", "Siempre espera a una persona", "firmar, enviar a terceros, pagar, radicar, publicar, borrar y decidir sobre personas", "gatebar") + "</div>")

CAP = "Flujo propuesto. Los pasos, los plazos y quién aprueba se ajustan con la dependencia antes del piloto."
two(3, "red", K4 + " &middot; Administrativo", "Gestión de convocatorias", [
    ("El problema es el volumen.", "Cada postulación trae varios soportes, y comprobarlos a mano exige tiempo justo antes del cierre."),
    ("El agente verifica documentos.", "Compara cada postulación con los términos y entrega la lista de faltantes con su evidencia."),
    ("La selección es humana.", "El agente no puntúa ni descarta personas.")
], lanes([("A", "Arma los términos", "parte de la plantilla y de la solicitud de la dependencia"), ("P", "Aprueba y ordena publicar", "requisitos, cronograma y criterios"),
          ("A", "Recibe y verifica soportes", "señala faltantes y prepara el aviso de subsanación"), ("P", "Evalúa y decide", "cumplimiento, puntajes y reclamaciones"),
          ("A", "Prepara los resultados", "acta, listado y correos a los postulantes"), ("P", "Firma y autoriza el envío", "los resultados quedan en firme")]), caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Actas y resoluciones", [
    ("Un documento espera al otro.", "El acta depende de que alguien ordene las notas, y la resolución depende del acta."),
    ("El agente encadena los dos documentos.", "Cada decisión del acta que requiera acto administrativo genera un proyecto de resolución con sus antecedentes."),
    ("La secretaría conserva la última palabra.", "Ningún acuerdo se da por aprobado a partir de una transcripción.")
], lanes([("A", "Ordena la sesión", "agenda, asistentes, notas y decisiones en la plantilla"), ("P", "Corrige y aprueba el acta", "secretaría y asistentes"),
          ("A", "Redacta la resolución", "con los antecedentes y las normas que cita el acta"), ("P", "Revisa y firma", "revisión jurídica y firma de la decanatura"),
          ("A", "Notifica y archiva", "versión firmada, anexos e interesados autorizados")]), caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Asesoría jurídica", [
    ("Primero, el plazo.", "El agente identifica el tipo de solicitud y propone la fecha límite de respuesta."),
    ("Después, las fuentes.", "Busca normas, conceptos previos y casos parecidos, y copia el fragmento exacto junto al enlace."),
    ("Un modelo puede inventar una cita.", "Por eso el abogado abre cada fuente antes de fijar la posición."),
    ("La información reservada se separa.", "Los expedientes con datos personales solo se procesan en un entorno autorizado por la Universidad.")
], lanes([("A", "Clasifica la solicitud", "tema, solicitante, urgencia y plazo propuesto"), ("A", "Reúne antecedentes", "normas, conceptos y respuestas anteriores, con enlace"),
          ("P", "Verifica y fija la posición", "el abogado confirma fuentes y criterio"), ("A", "Redacta la respuesta", "sigue esa posición y marca los puntos dudosos"),
          ("P", "Aprueba y firma", "con responsabilidad profesional sobre el texto")]), caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Financiero y logístico", [
    ("Los mismos datos se digitan varias veces.", "Una compra o un viaje pasa por cotizaciones, formatos, correos y soportes."),
    ("El agente llena y coteja.", "Toma los datos una sola vez y avisa si un valor o una fecha no coincide entre documentos."),
    ("El gasto lo autoriza su ordenador.", "El agente no tiene credenciales de pago.")
], lanes([("A", "Lee la solicitud", "necesidad, fechas, rubro y soportes que faltan"), ("P", "Confirma la necesidad", "y la disponibilidad presupuestal"),
          ("A", "Compara y diligencia", "cuadro de cotizaciones, formatos e itinerarios"), ("P", "Autoriza el gasto", "el ordenador aprueba o devuelve"),
          ("A", "Hace seguimiento", "entregas, vencimientos y legalización de soportes")]), caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Proyectos especiales", [
    ("La información vive dispersa.", "El avance real está repartido entre correos, actas y hojas de cálculo."),
    ("El agente mantiene una ficha por proyecto.", "Cada dato conserva el enlace al documento de donde salió."),
    ("Las alertas llegan con contexto.", "Además de avisar que un hito se atrasó, muestran qué lo detiene y a quién le corresponde.")
], lanes([("A", "Abre la ficha", "alcance, responsables, hitos y documentos base"), ("P", "Valida el plan", "la coordinación confirma fechas y metas"),
          ("A", "Consolida avances", "cruza correos, actas y tablas, y señala atrasos"), ("P", "Decide los ajustes", "prioridades, plazos y recursos"),
          ("A", "Prepara el informe", "avance por hito con evidencia enlazada"), ("P", "Aprueba la entrega", "a la decanatura o a la entidad aliada")]), caption=CAP)


def stage(t, a, p, o):
    return f'<div class="stage"><h3>{t}</h3>' + box("exec", "Agente", a) + box("hum", "Docente", p) + box("sys", "Resultado", o) + "</div>"


board(3, "magenta", "4 &middot; Soporte Administrativo FIA &middot; Investigación y extensión", "Gestión de la investigación y la extensión: apoyo a docentes",
      "Cuatro etapas acompañan al docente desde que aparece una convocatoria hasta el informe final. El resultado de cada una alimenta la siguiente.",
      LEGEND + '<div class="stages">'
      + stage("1. Rastreo de convocatorias", "busca en fuentes nacionales e internacionales, revisa requisitos y calcula la afinidad", "decide a cuáles vale la pena presentarse", "lista priorizada con fechas y alertas (Morfeo)")
      + stage("2. Formulación guiada por agentes", "propone árbol de problemas, objetivos, estado del arte y presupuesto", "aprueba cada fase antes de pasar a la siguiente", "documento completo con citas (Morfeo)")
      + stage("3. Banco de proyectos", "relaciona artículos y proyectos previos con la idea nueva", "confirma antecedentes, aliados y líneas afines", "grafo consultable de la producción (Bancolia)")
      + stage("4. Ejecución y seguimiento con agentes", "cruza cronograma, productos y gastos, y prepara informes", "valida la evidencia y envía", "Hermes al día y alertas a tiempo (Esperanza)")
      + '</div><p class="dg-note">Lo aprendido en la ejecución vuelve al banco de proyectos y sirve para la próxima convocatoria.</p>')

two(3, "magenta", "4 &middot; Soporte Administrativo FIA &middot; Investigación y extensión", "Ejecución y seguimiento con agentes", [
    ("El informe se arma durante el proyecto.", "Cada acta, artículo o factura se asocia con su compromiso en cuanto aparece."),
    ("El docente responde preguntas concretas.", "El agente pregunta «¿este taller cubre el producto 3?» y evita pedir el informe desde cero."),
    ("Hermes sigue siendo el sistema oficial.", "El agente prepara los campos; el docente los revisa y guarda.")
], lanes([("A", "Lee los compromisos", "cronograma, productos y presupuesto aprobados"), ("A", "Busca la evidencia", "correos, Drive, publicaciones y actas"),
          ("P", "Confirma lo cumplido", "el docente valida o descarta cada soporte"), ("A", "Redacta el informe", "avance, retrasos y productos pendientes"),
          ("P", "Revisa y guarda en Hermes", "el envío oficial es suyo")]), caption=CAP)

# ---------------------------------------------------------------- 5. Esperanza


def bot(gif, t, d, k):
    return f'<div class="box is-{k} bot"><img data-src="assets/images/esperanza-{gif}.gif" width="260" height="260" alt="Robot de la burbuja Esperanza, estado: {t.lower()}"><div><b>{t}</b><small>{d}</small></div></div>'


K5 = "5 &middot; Esperanza"
two(4, "cyan", K5, "Esperanza avisa cuándo hace falta una persona", [
    ("Es una burbuja sobre el escritorio.", "Muestra en qué van los agentes sin obligar a vigilar una terminal."),
    ("Su estado más importante es el ámbar.", "Con un signo de admiración y un sonido indica que un agente espera permiso o respuesta."),
    ("Un clic abre la conversación.", "Allí se lee lo que propone el agente y se contesta."),
    ("Fue desarrollada en el [LIA].", "Funciona con Claude Code, Codex, Pi, OpenCode y Antigravity, en macOS y Linux."),
], '<div class="dg"><div class="bots">' + bot("ready", "Disponible", "ningún agente trabaja ni pregunta", "sys") + bot("working", "Trabajando", "al menos un agente está en una tarea", "exec")
   + bot("needs-you", "Te necesita", "un agente espera permiso o respuesta", "hum") + bot("done", "Terminó", "la tarea está lista para revisar", "exec") + "</div></div>")
two(4, "cyan", K5, "Correo: «dime qué correos tuvimos hoy»", [
    ("La instrucción fija el límite.", "Consultar en modo de solo lectura, sin enviar ni modificar nada."),
    ("El agente busca en Gmail y agrupa.", "Devuelve temas y cantidades: gestión de investigación, movilidad, reuniones, foros y boletines."),
    ("Explica lo que dejó por fuera.", "Encontró seis correos de la noche anterior y avisa que no los contó."),
    ("El paso siguiente es responder.", "El agente deja el borrador y la persona decide si lo envía."),
], shot("esperanza-correo-consulta", 1568, 780, "Captura real: la persona pide el resumen de los correos del día y el agente consulta Gmail") + shot("esperanza-correo-respuesta", 1568, 948, "Captura real: el agente responde con los correos agrupados por tema y la burbuja indica que terminó", "is-tall"),
    caption="Captura real del asistente de escritorio. La consulta pidió omitir nombres, direcciones y asuntos.")
two(4, "cyan", K5, "Hermes: el agente propone y el docente aprueba", [
    ("Reúne evidencia de cuatro fuentes.", "Gmail, Drive y Sheets indican 9 de 12 talleres; el borrador en Docs todavía dice 6."),
    ("Muestra el antes y el después.", "El cambio se lee completo antes de tocar el formulario."),
    ("La burbuja pasa a ámbar.", "El estado «Necesita tu aprobación» se mantiene hasta que la persona responde."),
    ("Rechazar también es una salida.", "En ese caso, el texto original queda igual."),
], shot("hermes-demo-aprobacion", 1700, 1588, "Demostración: a la izquierda, el informe de Hermes con el texto anterior y el propuesto; a la derecha, la burbuja espera aprobación"),
    caption="Demostración con un proyecto ficticio. El asistente aparece como Dot, su nombre en desarrollo.")
two(4, "cyan", K5, "Hermes: un formulario real diligenciado con agentes", [
    ("El agente llenó campos en hermes.unal.edu.co.", "Registró equipo, fuentes de financiación y entidades participantes de una propuesta del laboratorio."),
    ("Los datos salieron de la propuesta.", "El agente los tomó del documento de formulación, sin digitarlos de nuevo."),
    ("El botón final es la puerta humana.", "El agente no envió la postulación: ese paso le corresponde al docente, después de revisar cada campo."),
], shot("hermes-formulario-real", 1300, 1200, "Captura real del formulario de Hermes con fuentes de financiación, entidades participantes y los botones para guardar"),
    caption="Captura real de Hermes UNAL, compuesta de dos partes de la misma página. Entidad y monto ocultos.")

# ---------------------------------------------------------------- 6. Bancolia
K6 = "6 &middot; Bancolia"
two(5, "green", K6, "Bancolia: la producción del laboratorio en un grafo", [
    ("Reúne 230 registros.", "Son 125 artículos y 105 proyectos, en 17 temas y 13 clústeres."),
    ("Cada sol es un trabajo.", "Los dorados son artículos y los verdes, proyectos; sus planetas guardan problema, novedad, resultados y productos."),
    ("Las líneas muestran parentescos.", "Unen un proyecto con los artículos afines y un artículo con los que amplía. Son similitudes de contenido que conviene confirmar."),
    ("Puede crecer a toda la Facultad.", "Hoy cubre el [LIA] y su grupo de investigación. El mismo esquema admite otros grupos."),
], shot("bancolia-constelacion", 1800, 1433, "Constelación tridimensional de Bancolia con artículos en dorado y proyectos en verde"),
    "is-figure-wide", 'Captura del tablero público: <a href="https://liaunal.github.io/bancoProyectosPapersLIA/" target="_blank" rel="noopener">liaunal.github.io/bancoProyectosPapersLIA</a>')
two(5, "green", K6, "Qué investigaciones se parecen a una idea", [
    ("Se elige un proyecto.", "Aquí, el ecosistema de agentes para el aprendizaje en ingeniería (Hermes 68372)."),
    ("Aparecen los cinco más afines.", "El primero, sobre agentes para desarrollar software, tiene similitud de 0,94."),
    ("Los demás abren conversaciones.", "Aguacate Hass en Caldas y dolor obstétrico también usan agentes, en otros dominios y con menor similitud."),
    ("Sirve antes de formular.", "Ayuda a encontrar antecedentes propios, posibles aliados y trabajo que ya está hecho."),
], shot("bancolia-afines", 1800, 1433, "Ficha de un proyecto en Bancolia con su novedad, resultados, aliados y los cinco trabajos más relacionados"), "is-figure-wide", "Captura de Bancolia con el proyecto H68372 seleccionado.")
two(5, "green", K6, "De los temas afines a la próxima idea", [
    ("Cada clúster resume una línea.", "Muestra novedades recientes y preguntas que quedaron abiertas."),
    ("Las ideas futuras ya están escritas.", "Salen de los trabajos previos, con el código del proyecto que las origina."),
    ("El agente también consulta el banco.", "Morfeo busca aquí antecedentes y capacidades mientras redacta una propuesta."),
], shot("bancolia-ideas", 1800, 1170, "Clústeres de Bancolia con novedades recientes e ideas para futuros proyectos"), "is-figure-wide", "Captura de la vista «Clústeres e ideas».")

# ---------------------------------------------------------------- 7. Morfeo
K7 = "7 &middot; Morfeo"
two(6, "blue", K7, "Morfeo busca convocatorias que encajen con la idea", [
    ("Parte del perfil del proyecto.", "Tema, sedes, experiencia e idiomas orientan la búsqueda."),
    ("Ordena por afinidad.", "Encontró siete convocatorias con puntajes de 20 a 63; cuatro siguen vigentes."),
    ("Dice la verdad incómoda.", "En las vigentes, Colombia no puede liderar: entra como socia o coaplicante."),
    ("El docente escoge.", "«Iniciar propuesta con esta» solo se activa con su clic."),
], shot("morfeo-convocatorias", 1800, 1458, "Tablero de Morfeo con siete convocatorias agrupadas por tema y ordenadas por afinidad"), "is-figure-wide", "Captura del 16 de diciembre de 2026 sobre una búsqueda del 24 de noviembre.")
two(6, "blue", K7, "Los requisitos se revisan antes de escribir", [
    ("Una fila por convocatoria.", "Rol de Colombia, cierre, consorcio, contrapartida, idioma y aval se comparan de un vistazo."),
    ("Las alertas evitan trabajo perdido.", "La convocatoria de mayor puntaje tiene una equis en el perfil: se dirige a educación preescolar y primaria."),
    ("El puntaje orienta; no decide.", "La afinidad temática no garantiza que el equipo sea elegible."),
], shot("morfeo-matriz", 1800, 1133, "Matriz de requisitos de Morfeo que compara rol, cierre, consorcio y perfil de cada convocatoria"), "is-figure-wide", "Captura de la vista «Matriz de requisitos».")
two(6, "blue", K7, "La formulación empieza por los árboles", [
    ("El agente propone la estructura.", "Problema, causas, fines y objetivos salen de los insumos que entrega el docente."),
    ("Cada nodo admite comentarios.", "El docente señala una caja, explica qué cambiar y el agente la reescribe."),
    ("No hay redacción sin aprobación.", "Los tres sellos verdes confirman que los árboles fueron aceptados antes de pasar al texto."),
], shot("morfeo-arbol", 1800, 1494, "Árbol de objetivos en Morfeo con las aprobaciones del problema, de los objetivos y de ambos árboles"), "is-figure-wide", "Captura de la propuesta Hermes 68372.")
two(6, "blue", K7, "Avanzar exige pasar por una compuerta", [
    ("Son 14 puntos de aprobación.", "Cubren insumos, problema, estado del arte, objetivos, metodología, presupuesto y cierre."),
    ("Cada fase deja un producto revisable.", "Si algo falla, se corrige esa parte sin rehacer el documento."),
    ("El resultado de este caso fue completo.", "Un documento de 57 páginas, 24 secciones y 96 referencias, en [PDF] y Word."),
], shot("morfeo-compuertas", 1800, 1362, "Tablero de Morfeo con 14 de 14 compuertas aprobadas y el estado de cada fase"), "is-figure-wide", "Captura de la vista «Pipeline y avance».")
two(6, "blue", K7, "Y la redacción se corrige sobre el documento", [
    ("Se marca el texto en el [PDF].", "El docente comenta, tacha, reemplaza o pide una redacción más natural."),
    ("El estilo tiene reglas propias.", "Morfeo detecta fórmulas repetidas, frases infladas y calcos del inglés, sin tocar cifras ni citas."),
    ("Los textos de esta presentación siguieron esas reglas.", "Después los revisa su autor, igual que cualquier otro borrador."),
], shot("morfeo-redaccion", 1900, 1111, "Visor de Morfeo con la propuesta en PDF y el panel para comentar, tachar, humanizar o reemplazar texto"), "is-figure-wide", "Captura de la vista «Previsualización PDF».")

# ---------------------------------------------------------------- 8. Cierre
board(7, "orange", "8 &middot; Cierre", "Por dónde empezar",
      "Un piloto corto, con un trámite frecuente y de bajo riesgo, permite comprobar si el recorrido funciona antes de llevarlo a otros temas.",
      '<div class="steps" style="--n:4">' + box("hum", "1. Elegir un trámite", "con un responsable que conozca el proceso y pueda aprobar cambios")
      + box("sys", "2. Medir cómo está hoy", "tiempo total, devoluciones y pasos que se repiten") + box("exec", "3. Probar en paralelo", "el agente prepara borradores mientras el proceso actual sigue igual")
      + box("hum", "4. Decidir con datos", "ampliar, corregir o detener según lo medido") + "</div>"
      + '<div class="fronts is-even">' + box("sys", "Lo que se necesita de la Facultad", "plantillas vigentes, casos anteriores, un responsable por tema y reglas sobre datos personales")
      + box("hum", "Lo que queda por acordar", "qué trámite va primero, quién aprueba y dónde se procesan los datos") + "</div>")

REFS = [
    "Alibaba Cloud. (2026). <em>Model Studio: Model pricing</em>. Tarifas internacionales, consultadas el 16 de diciembre de 2026. https://www.alibabacloud.com/help/en/model-studio/model-pricing",
    "Anthropic. (2024). <em>Building effective AI agents</em>. https://www.anthropic.com/engineering/building-effective-agents",
    "Anthropic. (2026). <em>Models overview</em>. Consultado el 16 de diciembre de 2026. https://platform.claude.com/docs/en/models/overview",
    "Becker, J., Rush, N., Barnes, E., &amp; Rein, D. (2025). Measuring the impact of early-2025 AI on experienced open-source developer productivity. METR. https://arxiv.org/abs/2507.09089",
    "DeepSeek. (2026). <em>Models &amp; pricing</em>. Consultado el 16 de diciembre de 2026. https://api-docs.deepseek.com/quick_start/pricing",
    "Google. (2026). <em>Gemini API pricing</em>. Consultado el 16 de diciembre de 2026. https://aistudio.google.com/docs/pricing",
    "Hou, X., Zhao, Y., Liu, Y., Yang, Z., Wang, K., Li, L., Luo, X., Lo, D., Grundy, J., &amp; Wang, H. (2024). Large language models for software engineering: A systematic literature review. <em>ACM Transactions on Software Engineering and Methodology, 33</em>(8), 1–79. https://doi.org/10.1145/3695988",
    "LIA UNAL. (2026). <em>Banco de proyectos y artículos LIA</em>. https://liaunal.github.io/bancoProyectosPapersLIA/",
    "LIA UNAL. (2026). <em>Esperanza Bubble</em>. https://github.com/amalvarezme/esperanza-bubble",
    "OpenAI. (2026). <em>API pricing</em>. Consultado el 16 de diciembre de 2026. https://developers.openai.com/api/docs/pricing",
    "Paradis, E., Grey, K., Madison, Q., Nam, D., Macvean, A., Meimand, V., Zhang, N., Ferrari-Church, B., &amp; Chandra, S. (2024). How much does AI impact development speed? An enterprise-based randomized controlled trial. https://arxiv.org/abs/2410.12944",
    "Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., &amp; Cao, Y. (2022). ReAct: Synergizing reasoning and acting in language models. https://arxiv.org/abs/2210.03629",
]
refs = "".join("<li>" + re.sub(r"(https://\S+)", r'<a href="\1" target="_blank" rel="noopener">\1</a>', r) + "</li>" for r in REFS)
add(7, "orange", f'<div class="slide-content"><p class="slide-kicker">8 &middot; Cierre</p><h2>Fuentes</h2><ul class="slide-references">{refs}</ul></div>', "is-wide is-refs")

MODS = ["1. Chat y agentes", "2. La IA en el software", "3. Marcas y modelos", "4. Soporte Administrativo FIA", "5. Esperanza", "6. Bancolia", "7. Morfeo", "8. Cierre"]
rail = "".join(f'<div class="rail-module" data-deck="fia" data-module="{i}"><button class="rail-title">{m}</button><div class="rail-dots" id="dots-{i}"></div></div>' for i, m in enumerate(MODS))

HTML = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>Agentes de IA para la FIA | LIA UNAL</title>
<meta name="description" content="Agentes de IA para el soporte administrativo y la investigación en la Facultad de Ingeniería y Arquitectura, UNAL sede Manizales">
<link rel="icon" href="assets/images/logo_labIA.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Source+Serif+4:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
</head>
<body>
<div class="ambient"></div>
<div class="deck-app">
<div class="rail-bar-wrapper"><nav class="rail" aria-label="Módulos">{rail}</nav></div>
<div class="stage-layout"><main class="viewport" id="viewport">
{chr(10).join(SLIDES)}
</main></div>
<footer class="deck-controls">
<p class="running-title"></p>
<img class="controls-logo controls-logo-unal" src="assets/images/escudo_unal.png" alt="Universidad Nacional de Colombia">
<img class="controls-logo" src="assets/images/logo_labIA.png" alt="Laboratorio de Inteligencia Artificial UNAL">
<button type="button" id="prev" class="ghost" aria-label="Diapositiva anterior" title="Anterior"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15 5 L8 12 L15 19"/></svg></button>
<span id="counter"></span>
<button type="button" id="next" class="solid" aria-label="Diapositiva siguiente" title="Siguiente"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 5 L16 12 L9 19"/></svg></button>
</footer>
</div>
<script src="assets/js/app.js"></script>
</body>
</html>
"""
(ROOT / "index.html").write_text(HTML)
print(f"{len(SLIDES)} diapositivas -> index.html")
