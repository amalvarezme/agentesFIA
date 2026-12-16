#!/usr/bin/env python3
"""Genera index.html: python3 scripts/build_deck.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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



def ciclo():
    """Circuito de seis bloques: 3x2 en pantallas anchas, 2x3 en celular vertical."""
    pasos = [("hum", "1. Intención", "¿qué y para quién?"), ("sys", "2. Diseño", "la IA propone, la persona elige"), ("exec", "3. Construcción", "código y pruebas"),
             ("sys", "4. Verificación", "la IA prueba, la persona revisa"), ("hum", "5. Entrega", "aprobar y publicar"), ("exec", "6. Exploración", "lee lo que ya existe")]
    cells = ""
    for i, (k, n, d) in enumerate(pasos, 1):
        cells += f'<div class="box is-{k} b{i}"><b>{n}</b><small>{d}</small></div><span class="arr a{i}" aria-hidden="true">→</span>'
    return ('<div class="dg"><p class="dg-title">Un ciclo que se repite</p><div class="dg-legend"><span style="--c:#66862e">La IA ejecuta</span><span style="--c:#a8781a">La persona decide</span><span style="--c:#4e93b0">Trabajo conjunto</span></div>'
            f'<div class="loop">{cells}<div class="ctx"><b>Contexto del proyecto</b><small>reglas, memoria y plantillas disponibles en cada vuelta</small></div></div></div>')


CICLO = ciclo()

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
    """Dos carriles intercalados: cada paso ocupa dos medias filas y empieza media fila después del anterior."""
    lis, start, end = "", 0, {"A": 1, "P": 1}
    for i, (who, title, detail) in enumerate(steps, 1):
        start = max(start + 1, end[who])
        end[who] = start + 2
        k = "exec" if who == "A" else "hum"
        lis += f'<li class="is-{k}" style="--r:{start} / span 2"><span class="num">{i}</span><div class="box"><b>{title}</b><small>{detail}</small></div></li>'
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
        <span class="cover-member-role">Profesor Asociado, Facultad de Ingeniería y Arquitectura<br>Director del LIA-UNAL</span>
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

two(0, "blue", "1 &middot; Chat y agentes", "¿Qué tiene un agente por dentro?", [
    ("El modelo decide el siguiente paso.", "Lee el objetivo, elige una herramienta y mira qué devolvió antes de continuar."),
    ("Sin herramientas no pasa de ser un chat.", "Los permisos se conceden uno a uno: leer el correo no implica poder enviarlo."),
    ("Las reglas se escriben una vez.", "Plantillas, plazos y criterios de la Facultad quedan en archivos que el agente consulta en cada tarea."),
    ("Se detiene cuando corresponde.", "Un agente puede pausar en un punto de control, o al encontrar un obstáculo, y esperar a una persona <cite>(Anthropic, 2024)</cite>."),
], '<div class="dg"><div class="parts">'
   + box("sys", "Modelo de lenguaje", "interpreta el objetivo y decide el siguiente paso", "core")
   + box("exec", "Herramientas", "correo, calendario, Drive, Hermes, navegador")
   + box("exec", "Memoria", "decisiones, versiones y casos anteriores")
   + box("exec", "Reglas y plantillas", "formatos, normas y plazos de la Facultad")
   + box("exec", "Registro", "¿qué consultó, qué cambió y cuándo?")
   + box("hum", "Punto de control humano", "antes de firmar, enviar, pagar o radicar", "core gatebar")
   + "</div></div>")

# ---------------------------------------------------------------- 2. IA en el software
two(1, "green", "2 &middot; La IA en el software", "Lo que el desarrollo de software ya aprendió", [
    ("La [IA] entró en todas las etapas.", "Los modelos de lenguaje apoyan requisitos, diseño, código, pruebas y mantenimiento <cite>(Hou et al., 2024)</cite>."),
    ("El trabajo difícil cambió de lugar.", "Escribir toma menos tiempo; definir bien el encargo y verificar el resultado toma más."),
    ("El contexto pasó a ser un activo.", "Los equipos guardan reglas y memoria del proyecto para que el agente no empiece de cero."),
    ("Un trámite tiene la misma forma.", "Hay una solicitud, unas reglas, un documento y una firma; por eso el método se puede trasladar a la Facultad."),
], CICLO)


def row(name, s, *segs):
    return f'<span>{name}</span><div style="--s:{s}">' + "".join(f'<div class="box is-{k}">{t}</div>' for k, t in segs) + "</div>"


two(1, "yellow", "2 &middot; La IA en el software", "¿Qué hace la [IA] y qué decide la persona?", [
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




def tb(head, rows, cls=""):
    """Tabla en unidades em dentro de un .dg: se reduce con el esquema y pasa a tarjetas en el celular."""
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr" + (' class="total"' if r[0] == "<b>Total</b>" else "") + ">" + "".join(f'<td data-label="{h.replace("[", "").replace("]", "")}">' + (f"<div>{c}</div>" if c else "") + "</td>" for h, c in zip(head, r)) + "</tr>" for r in rows)
    return f'<table class="tb {cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


K3 = "3 &middot; Marcas y modelos"
two(2, "purple", K3, "Marca, modelo y agente son cosas distintas", [
    ("La marca es la empresa.", "Vende el acceso a sus modelos por suscripción o por consumo."),
    ("El modelo es el motor.", "Hay uno mayor para tareas difíciles y otro ligero para el volumen."),
    ("El agente es el vehículo.", "Claude Code, Codex o Antigravity le dan al modelo archivos, herramientas y permisos."),
    ("El plan define cuánto se usa.", "Los planes avanzados amplían los límites; los de equipo agregan administración y otro trato de los datos."),
], '<div class="dg"><p class="dg-title">Costo mensual por suscripción</p>' + tb(["Marca", "Modelos", "Chat y agente", "Individual", "Avanzado", "Equipo, por persona"], [
    ("<b>Anthropic</b>", "Claude Fable, Opus, Sonnet y Haiku", "Claude y Claude Code", "US$20<small>Pro</small>", "US$100&nbsp;a&nbsp;200<small>Max y Ultra</small>", "US$25<small>Team</small>"),
    ("<b>OpenAI</b>", "GPT-6 Astra, Sol, Terra y Luna", "ChatGPT y Codex", "US$20<small>Plus</small>", "US$100&nbsp;a&nbsp;500<small>Pro</small>", "COP&nbsp;91.400<small>Business</small>"),
    ("<b>Google</b>", "Gemini 4 y 3", "Gemini y Antigravity", "US$20<small>AI Pro</small>", "US$100&nbsp;a&nbsp;200<small>AI Ultra</small>", "US$25<small>Team</small>"),
    ("<b>Alibaba</b>", "Qwen3.8 y Qwen4", "Qwen y Qwen Code", "US$50<small>Coding&nbsp;Plan</small>", "Sin dato", "Sin dato"),
    ("<b>DeepSeek</b>", "V4 Pro y V4.1 Flash", "DeepSeek", "Por uso", "Por uso", "Por uso"),
]) + '<p class="dg-note">Precios publicados, con pago mensual, consultados el 16 de diciembre de 2026; pueden variar por impuestos y tasa de cambio. En Colombia, ChatGPT Plus aparece a COP 99.900 y Google AI Pro a COP 79.000.</p></div>', "is-figure-wide")

board(2, "purple", K3, "¿Modelos locales o por suscripción?",
      "La suscripción conviene para el trabajo diario. El equipo propio se justifica cuando los datos no deben salir de la Universidad.",
      tb(["Equipo", "Precio aproximado", "Modelos abiertos que puede correr", "Energía al año"], [
          ("<b>Mac mini M5 Pro</b><small>64 GB</small>", "US$3.199<small>COP 11 millones</small>", "gpt-oss-20b y Qwen4-35B, comprimidos", "hasta COP 1,2 millones"),
          ("<b>Mini PC Beelink GTR9 Pro</b><small>128 GB</small>", "US$4.349<small>COP 15 millones</small>", "gpt-oss-120b, entre 34 y 55 tokens por segundo", "hasta COP 1,1 millones"),
          ("<b>NVIDIA DGX Spark</b><small>128 GB</small>", "US$4.699 a 6.950<small>COP 16 a 24 millones</small>", "gpt-oss-120b, entre 39 y 60 tokens por segundo", "hasta COP 1,9 millones"),
          ("<b>Mac Studio M5 Ultra</b><small>96 a 512 GB</small>", "US$5.499 a 18.299<small>COP 19 a 64 millones</small>", "modelos medianos; con 512 GB, de unos 320.000 millones de parámetros (estimado)", "hasta COP 3,8 millones"),
      ]) + '<div class="stages">'
      + box("hum", "Local: mantenimiento", "Exige energía, respaldos, actualizaciones y una persona a cargo. Si el equipo falla, el servicio se detiene.")
      + box("hum", "Local: desgaste", "El calor y el uso continuo envejecen memoria, disco y ventilación. Meta registró 419 interrupciones en 54 días con 16.384 GPU; 78 % fue por hardware.")
      + box("hum", "Local: incompatibilidad", "Un modelo nuevo puede no abrir hasta actualizar el programa, o no caber: DeepSeek V4 Pro y Kimi K3 superan estos equipos.")
      + box("exec", "Suscripción: flexibilidad", "Se cambia de plan o de marca cada mes, llega el modelo más reciente y no hay equipo que reponer. A cambio, hay límites de uso.")
      + '</div><p class="dg-note">Conversión con la TRM del 16 de diciembre de 2026 (COP 3.505), sin impuestos ni envío. Energía: consumo máximo todo el año, con un supuesto de COP 900 por kWh.</p>')

board(2, "purple", K3, "¿Qué hacen con los datos?",
      "La diferencia está en el tipo de cuenta: los planes personales pueden usar las conversaciones para entrenar; los institucionales, por defecto, no.",
      tb(["Proveedor", "Planes personales", "Planes institucionales y [API]", "Principios y normas"], [
          ("<b>Anthropic</b>", "Entrena con los chats, salvo que la persona lo desactive. Si lo permite, guarda copias sin identificar hasta 5 años.", "No entrena por defecto. La [API] borra los datos en 30 días, con excepciones.", "Constitución de Claude, Política de uso y Política de escalamiento responsable"),
          ("<b>OpenAI</b>", "Entrena por defecto en Free, Plus y Pro; se puede desactivar. Un chat eliminado se borra en 30 días.", "No entrena por defecto en Business, Enterprise, Edu ni [API]. Los registros de la [API] duran hasta 30 días.", "Model Spec y Políticas de uso"),
          ("<b>Google</b>", "Depende del ajuste de historial de Gemini. Borra a los 18 meses; lo revisado por personas dura hasta 3 años.", "No entrena con datos de Workspace ni de Education. La [API] gratuita sí usa el contenido; la de pago, no.", "Principios de [IA] y Política de usos prohibidos"),
      ], "is-text") + box("hum", "Para la Universidad", "Usar cuentas institucionales, desactivar el entrenamiento en las personales y no subir expedientes ni datos reservados. En Colombia rige la Ley 1581 de 2012 sobre datos personales.", "gatebar")
      + '<p class="dg-note">Políticas consultadas el 16 de diciembre de 2026. Cambian con frecuencia; conviene revisarlas antes de contratar.</p>')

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
A_ITEMS = [("Gestión de convocatorias", "términos y postulaciones"), ("Actas y resoluciones", "del comité a la firma"),
           ("Asesoría jurídica", "consultas y conceptos"), ("Financiero y logístico", "compras, viajes y eventos"),
           ("Proyectos especiales", "hitos y avances")]
I_ITEMS = [("Rastreo de convocatorias", "¿qué se abre?"), ("Formulación guiada", "de la idea al texto"),
           ("Banco de proyectos", "¿qué se ha hecho?"), ("Ejecución y seguimiento", "informes y plazos")]
board(3, "red", K4, "La propuesta: agentes que preparan, personas que deciden",
      "Dos frentes con una misma regla: nada sale de la Facultad sin la aprobación de un responsable.",
      box("sys", "Entradas", "correo, Hermes, formularios y Drive", "band")
      + '<div class="fronts"><div class="front"><h3>Administrativo [FIA]</h3><div>'
      + "".join(box("exec", t, d, "span" if i == 4 else "") for i, (t, d) in enumerate(A_ITEMS))
      + '</div></div><div class="front"><h3>Investigación y extensión: apoyo a docentes</h3><div>' + "".join(box("exec", t, d) for t, d in I_ITEMS)
      + "</div></div></div>" + box("hum", "Control humano", "un responsable aprueba, corrige o devuelve", "band gatebar")
      + box("sys", "Salidas", "documento firmado, correo enviado y Hermes al día", "band"))

board(3, "red", K4, "Un mismo recorrido para todos los trámites",
      "La persona interviene una vez que el borrador existe y antes de que produzca efectos. Lo que cambia entre temas son las fuentes, la plantilla y quién aprueba.",
      LEGEND + '<div class="steps" style="--n:6">'
      + box("sys", "1. Llega", "una solicitud por correo, formulario o Hermes") + box("exec", "2. Clasifica", "identifica el tipo de trámite, el plazo y lo que falta")
      + box("exec", "3. Prepara", "redacta sobre la plantilla y cita sus fuentes") + box("hum", "4. Revisa", "aprueba, corrige o rechaza con un motivo", "gatebar")
      + box("exec", "5. Ejecuta", "solo la acción aprobada, con esos datos") + box("sys", "6. Registra", "¿quién aprobó, qué versión y cuándo?")
      + '</div><p class="dg-note">Si la persona corrige, el trámite vuelve al paso 3 y la corrección queda como regla para los casos siguientes.</p>'
      + '<div class="fronts is-even">' + box("exec", "El agente puede hacerlo solo", "leer, buscar, comparar, resumir, redactar borradores, calcular plazos y avisar")
      + box("hum", "Siempre espera a una persona", "firmar, enviar a terceros, pagar, radicar, publicar, borrar y decidir sobre personas", "gatebar") + "</div>")

CAP = "Flujo propuesto. Los pasos, los plazos y quién aprueba se ajustan con la dependencia antes del piloto."
two(3, "red", K4 + " &middot; Administrativo", "Gestión de convocatorias", [
    ("El problema es el volumen.", "Cada postulación trae varios soportes, y comprobarlos a mano exige tiempo justo antes del cierre."),
    ("El agente verifica documentos.", "Compara cada postulación con los términos y entrega la lista de faltantes con su evidencia."),
    ("La selección es humana.", "El agente no puntúa ni descarta personas.")
], lanes([("A", "Arma los términos", "con la plantilla y la solicitud"), ("P", "Aprueba y ordena publicar", "requisitos, cronograma y criterios"),
          ("A", "Recibe y verifica soportes", "lista faltantes y prepara avisos"), ("P", "Evalúa y decide", "puntajes y reclamaciones"),
          ("A", "Prepara los resultados", "acta, listado y correos"), ("P", "Firma y autoriza el envío", "los resultados quedan en firme")]), cls="is-flow", caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Actas y resoluciones", [
    ("Un documento espera al otro.", "El acta depende de que alguien ordene las notas, y la resolución depende del acta."),
    ("El agente encadena los dos documentos.", "Cada decisión del acta que requiera acto administrativo genera un proyecto de resolución con sus antecedentes."),
    ("La secretaría conserva la última palabra.", "Ningún acuerdo se da por aprobado a partir de una transcripción.")
], lanes([("A", "Ordena la sesión", "notas y decisiones en plantilla"), ("P", "Corrige y aprueba el acta", "secretaría y asistentes"),
          ("A", "Redacta la resolución", "con antecedentes y normas"), ("P", "Revisa y firma", "jurídica y decanatura"),
          ("A", "Notifica y archiva", "versión firmada y anexos")]), cls="is-flow", caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Asesoría jurídica", [
    ("Primero, el plazo.", "El agente identifica el tipo de solicitud y propone la fecha límite de respuesta."),
    ("Después, las fuentes.", "Busca normas, conceptos previos y casos parecidos, y copia el fragmento exacto junto al enlace."),
    ("Un modelo puede inventar una cita.", "Por eso el abogado abre cada fuente antes de fijar la posición."),
    ("La información reservada se separa.", "Los expedientes con datos personales solo se procesan en un entorno autorizado por la Universidad.")
], lanes([("A", "Clasifica la solicitud", "tema, urgencia y plazo"), ("A", "Reúne antecedentes", "normas y conceptos, con enlace"),
          ("P", "Verifica y fija la posición", "el abogado confirma las fuentes"), ("A", "Redacta la respuesta", "y marca los puntos dudosos"),
          ("P", "Aprueba y firma", "responde por el texto")]), cls="is-flow", caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Financiero y logístico", [
    ("Los mismos datos se digitan varias veces.", "Una compra o un viaje pasa por cotizaciones, formatos, correos y soportes."),
    ("El agente llena y coteja.", "Toma los datos una sola vez y avisa si un valor o una fecha no coincide entre documentos."),
    ("El gasto lo autoriza su ordenador.", "El agente no tiene credenciales de pago.")
], lanes([("A", "Lee la solicitud", "fechas, rubro y faltantes"), ("P", "Confirma la necesidad", "y la disponibilidad presupuestal"),
          ("A", "Compara y diligencia", "cotizaciones y formatos"), ("P", "Autoriza el gasto", "el ordenador aprueba o devuelve"),
          ("A", "Hace seguimiento", "entregas y legalización")]), cls="is-flow", caption=CAP)
two(3, "red", K4 + " &middot; Administrativo", "Proyectos especiales", [
    ("La información vive dispersa.", "El avance real está repartido entre correos, actas y hojas de cálculo."),
    ("El agente mantiene una ficha por proyecto.", "Cada dato conserva el enlace al documento de donde salió."),
    ("Las alertas llegan con contexto.", "Además de avisar que un hito se atrasó, muestran qué lo detiene y a quién le corresponde.")
], lanes([("A", "Abre la ficha", "alcance, responsables e hitos"), ("P", "Valida el plan", "la coordinación confirma metas"),
          ("A", "Consolida avances", "cruza fuentes y señala atrasos"), ("P", "Decide los ajustes", "prioridades, plazos y recursos"),
          ("A", "Prepara el informe", "avance por hito, con evidencia"), ("P", "Aprueba la entrega", "a decanatura o al aliado")]), cls="is-flow", caption=CAP)


def stage(t, a, p, o):
    return f'<div class="stage"><h3>{t}</h3>' + box("exec", "Agente", a) + box("hum", "Docente", p) + box("sys", "Resultado", o) + "</div>"


board(3, "magenta", "4 &middot; Soporte Administrativo FIA &middot; Investigación y extensión", "Gestión de la investigación y la extensión: apoyo a docentes",
      "Cuatro etapas acompañan al docente desde que aparece una convocatoria hasta el informe final. El resultado de cada una alimenta la siguiente.",
      LEGEND + '<div class="stages">'
      + stage("1. Rastreo de convocatorias", "busca, revisa requisitos y calcula la afinidad", "decide a cuáles presentarse", "lista con fechas y alertas (Morfeo)")
      + stage("2. Formulación guiada", "propone árboles, objetivos y presupuesto", "aprueba cada fase", "documento con citas (Morfeo)")
      + stage("3. Banco de proyectos", "relaciona trabajos previos con la idea", "confirma antecedentes y aliados", "grafo de la producción (Bancolia)")
      + stage("4. Ejecución y seguimiento", "cruza productos y gastos, y prepara informes", "valida la evidencia y envía", "Hermes al día y alertas (AgenteLIAUNAL)")
      + '</div><p class="dg-note">Lo aprendido en la ejecución vuelve al banco de proyectos y sirve para la próxima convocatoria.</p>')

two(3, "magenta", "4 &middot; Soporte Administrativo FIA &middot; Investigación y extensión", "Ejecución y seguimiento con agentes", [
    ("El informe se arma durante el proyecto.", "Cada acta, artículo o factura se asocia con su compromiso en cuanto aparece."),
    ("El docente responde preguntas concretas.", "El agente pregunta «¿este taller cubre el producto 3?» y evita pedir el informe desde cero."),
    ("Hermes sigue siendo el sistema oficial.", "El agente prepara los campos; el docente los revisa y guarda.")
], lanes([("A", "Lee los compromisos", "cronograma y presupuesto"), ("A", "Busca la evidencia", "correos, Drive y actas"),
          ("P", "Confirma lo cumplido", "valida o descarta cada soporte"), ("A", "Redacta el informe", "avance y pendientes"),
          ("P", "Revisa y guarda en Hermes", "el envío oficial es suyo")]), cls="is-flow", caption=CAP)

# ---------------------------------------------------------------- 5. AgenteLIAUNAL


def bot(gif, t, d, k):
    return f'<div class="box is-{k} bot"><img data-src="assets/images/agenteliaunal-{gif}.gif" width="260" height="260" alt="Robot de la burbuja AgenteLIAUNAL, estado: {t.lower()}"><div><b>{t}</b><small>{d}</small></div></div>'


K5 = "5 &middot; AgenteLIAUNAL"
two(4, "cyan", K5, "AgenteLIAUNAL avisa cuándo hace falta una persona", [
    ("Es una burbuja sobre el escritorio.", "Muestra en qué van los agentes sin obligar a vigilar una terminal."),
    ("Su estado más importante es el ámbar.", "Con un signo de admiración y un sonido indica que un agente espera permiso o respuesta."),
    ("Un clic abre la conversación.", "Allí se lee lo que propone el agente y se contesta."),
    ("Fue desarrollado en el [LIA].", "Funciona con Claude Code, Codex, Pi, OpenCode y Antigravity, en macOS y Linux."),
], '<div class="dg"><div class="bots">' + bot("ready", "Disponible", "ningún agente trabaja ni pregunta", "sys") + bot("working", "Trabajando", "al menos un agente está en una tarea", "exec")
   + bot("needs-you", "Te necesita", "un agente espera permiso o respuesta", "hum") + bot("done", "Terminó", "la tarea está lista para revisar", "exec") + "</div></div>")
two(4, "cyan", K5, "Correo: «dime qué correos tuvimos hoy»", [
    ("La instrucción fija el límite.", "Consultar en modo de solo lectura, sin enviar ni modificar nada."),
    ("El agente busca en Gmail y agrupa.", "Devuelve temas y cantidades: gestión de investigación, movilidad, reuniones, foros y boletines."),
    ("Explica lo que dejó por fuera.", "Encontró seis correos de la noche anterior y avisa que no los contó."),
    ("El paso siguiente es responder.", "El agente deja el borrador y la persona decide si lo envía."),
], shot("agenteliaunal-correo-consulta", 1568, 780, "Captura real: la persona pide el resumen de los correos del día y el agente consulta Gmail") + shot("agenteliaunal-correo-respuesta", 1568, 948, "Captura real: el agente responde con los correos agrupados por tema y la burbuja indica que terminó", "is-tall"),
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
two(5, "green", K6, "¿Qué investigaciones se parecen a una idea?", [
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
board(7, "orange", "8 &middot; Cierre", "¿Por dónde empezar?",
      "Un piloto corto, con un trámite frecuente y de bajo riesgo, permite comprobar si el recorrido funciona antes de llevarlo a otros temas.",
      '<div class="steps" style="--n:4">' + box("hum", "1. Elegir un trámite", "con un responsable que conozca el proceso y pueda aprobar cambios")
      + box("sys", "2. Medir cómo está hoy", "tiempo total, devoluciones y pasos que se repiten") + box("exec", "3. Probar en paralelo", "el agente prepara borradores mientras el proceso actual sigue igual")
      + box("hum", "4. Decidir con datos", "ampliar, corregir o detener según lo medido") + "</div>"
      + '<div class="fronts is-even">' + box("sys", "Lo que se necesita de la Facultad", "plantillas vigentes, casos anteriores, un responsable por tema y reglas sobre datos personales")
      + box("hum", "Lo que queda por acordar", "¿qué trámite va primero?, ¿quién aprueba?, ¿dónde se procesan los datos?") + "</div>")

def gantt(rows):
    out = '<div class="gantt"><span></span>' + "".join(f"<b>Mes {m}</b>" for m in range(1, 5))
    for i, (name, ini, fin, k) in enumerate(rows, 2):
        out += f'<span style="grid-row:{i}">{name}</span><i class="is-{k}" style="grid-row:{i};grid-column:{ini + 1} / {fin + 2}"></i>'
    return out + "</div>"


board(7, "orange", "8 &middot; Cierre", "¿Qué necesitamos?",
      "Dos estudiantes y dos equipos de cómputo, durante cuatro meses, para entregar un piloto en uso y medido.",
      tb(["Recurso", "Cantidad", "Valor unitario", "Duración", "Subtotal"], [
          ("Estudiante auxiliar de posgrado", "2", "COP 3,5 millones al mes", "4 meses", "COP 28 millones"),
          ("Mini PC (Beelink o Mac mini)", "2", "COP 12 millones", "compra única", "COP 24 millones"),
          ("<b>Total</b>", "", "", "4 meses", "<b>COP 52 millones</b>"),
      ], "is-money") + '<p class="dg-title">Cronograma</p>' + gantt([
          ("Elegir trámites y medir la línea base", 1, 1, "hum"), ("Instalar equipos, cuentas y permisos", 1, 1, "exec"),
          ("Construir agentes y plantillas", 2, 3, "exec"), ("Piloto en paralelo con la dependencia", 3, 4, "hum"), ("Medir, documentar y entregar", 4, 4, "sys")])
      + '<p class="dg-note">Valores aproximados. No incluyen suscripciones a modelos ni impuestos.</p>')

REFS = [
    "Alibaba Cloud. (2026). <em>Model Studio: Model pricing</em>. Tarifas internacionales, consultadas el 16 de diciembre de 2026. https://www.alibabacloud.com/help/en/model-studio/model-pricing",
    "Anthropic. (2024). <em>Building effective AI agents</em>. https://www.anthropic.com/engineering/building-effective-agents",
    "Anthropic. (2026). <em>Models overview</em>. Consultado el 16 de diciembre de 2026. https://platform.claude.com/docs/en/models/overview",
    "Becker, J., Rush, N., Barnes, E., &amp; Rein, D. (2025). Measuring the impact of early-2025 AI on experienced open-source developer productivity. METR. https://arxiv.org/abs/2507.09089",
    "DeepSeek. (2026). <em>Models &amp; pricing</em>. Consultado el 16 de diciembre de 2026. https://api-docs.deepseek.com/quick_start/pricing",
    "Google. (2026). <em>Gemini API pricing</em>. Consultado el 16 de diciembre de 2026. https://aistudio.google.com/docs/pricing",
    "Hou, X., Zhao, Y., Liu, Y., Yang, Z., Wang, K., Li, L., Luo, X., Lo, D., Grundy, J., &amp; Wang, H. (2024). Large language models for software engineering: A systematic literature review. <em>ACM Transactions on Software Engineering and Methodology, 33</em>(8), 1–79. https://doi.org/10.1145/3695988",
    "LIA UNAL. (2026). <em>Banco de proyectos y artículos LIA</em>. https://liaunal.github.io/bancoProyectosPapersLIA/",
    "LIA UNAL. (2026). <em>AgenteLIAUNAL</em>. <a href=\"https://github.com/amalvarezme/esperanza-bubble\" target=\"_blank\" rel=\"noopener\">Repositorio en GitHub</a>",
    "OpenAI. (2026). <em>API pricing</em>. Consultado el 16 de diciembre de 2026. https://developers.openai.com/api/docs/pricing",
    "Paradis, E., Grey, K., Madison, Q., Nam, D., Macvean, A., Meimand, V., Zhang, N., Ferrari-Church, B., &amp; Chandra, S. (2024). How much does AI impact development speed? An enterprise-based randomized controlled trial. https://arxiv.org/abs/2410.12944",
    "Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., &amp; Cao, Y. (2022). ReAct: Synergizing reasoning and acting in language models. https://arxiv.org/abs/2210.03629",
]
REFS2 = [
    "AgentTeamPlan. (2026). <em>NVIDIA DGX Spark price in the US</em>. https://agentteamplan.com/blog/dgx-spark-price",
    "Alibaba Cloud. (2026). <em>Coding Plan</em>. https://www.alibabacloud.com/help/en/model-studio/coding-plan",
    "Anthropic. (2026). <em>Claude pricing</em>. https://claude.com/pricing",
    "Anthropic. (2026). <em>Privacy policy</em>. https://www.anthropic.com/legal/privacy",
    "Anthropic. (2026). <em>How long do you store my data?</em> https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data",
    "Apple. (2026). <em>Mac mini, M5 Pro, 64 GB</em>. https://www.apple.com/shop/buy-mac/mac-mini/m5-pro-chip-18-core-cpu-20-core-gpu-64gb-memory-1tb-storage",
    "CTAIO. (2026). <em>Best hardware for local LLMs</em>. https://ctaio.dev/en/local-ai/hardware/",
    "Google. (2026). <em>Gemini Apps Privacy Hub</em>. https://support.google.com/gemini/answer/13594961",
    "Google. (2026). <em>Gemini for Education</em>. https://edu.google.com/ai/gemini-for-education/",
    "Google. (2026). <em>Google AI subscriptions</em>. https://gemini.google/us/subscriptions/",
    "Grattafiori, A., et al. (2024). The Llama 3 herd of models. https://arxiv.org/abs/2407.21783",
    "Layer3 Labs. (2026). <em>Best Ryzen AI mini PCs</em>. https://www.layer3labs.io/gear/ryzen-ai-mini-pcs",
    "Ley 1581 de 2012. Protección de datos personales. Congreso de la República de Colombia.",
    "Mozilla. (2026). <em>Unknown model architecture: qwen35</em>. https://github.com/mozilla-ai/llamafile/issues/910",
    "NVIDIA Review. (2026). <em>DGX Spark vs Strix Halo vs Mac Studio</em>. https://nvidiareview.com/dgx-spark-vs-strix-halo-vs-mac-studio/",
    "OpenAI. (2026). <em>ChatGPT pricing</em>. https://chatgpt.com/pricing",
    "OpenAI. (2026). <em>Data controls FAQ</em>. https://help.openai.com/en/articles/7730893-data-controls-faq",
    "OpenAI. (2026). <em>Enterprise privacy</em>. https://openai.com/enterprise-privacy/",
]
for titulo, lista in (("Fuentes: conceptos, evidencia y modelos", REFS), ("Fuentes: suscripciones, equipos y datos", REFS2)):
    refs = "".join("<li>" + re.sub(r"(?<!\")(https://\S+)", r'<a href="\1" target="_blank" rel="noopener">\1</a>', r) + "</li>" for r in lista)
    add(7, "orange", f'<div class="slide-content"><p class="slide-kicker">8 &middot; Cierre</p><h2>{titulo}</h2><ul class="slide-references">{refs}</ul></div>', "is-wide is-refs")

MODS = ["1. Chat y agentes", "2. La IA en el software", "3. Marcas y modelos", "4. Soporte Administrativo FIA", "5. AgenteLIAUNAL", "6. Bancolia", "7. Morfeo", "8. Cierre"]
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
