"""
Motor de generación de Gráficas Didácticas (PNG), Presentaciones PowerPoint (.pptx)
y Documentos PDF (.pdf) con Guía del Capacitador para ISO/IEC 27001:2022 Auditor Líder (PECB / IRCA).
"""
import io
import os
import sys
import textwrap
import zipfile
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from fpdf import FPDF

from .data_lead_auditor_slides import LEAD_AUDITOR_SLIDE_DECKS

# Reutilizamos la misma carpeta estática de gráficas (prefijo la_*.png)
if getattr(sys, 'frozen', False):
    SLIDES_IMG_DIR = os.path.join(sys._MEIPASS, 'app', 'static', 'capacitacion', 'slides_img')
else:
    SLIDES_IMG_DIR = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), 'static', 'capacitacion', 'slides_img'
    )

# Paleta Corporativa ISO 27001 Auditor Líder (Ejecutivo Oscuro + Esmeralda + Oro)
DARK = (15, 23, 42)          # #0F172A Slate 900
NAVY = (23, 37, 84)          # #172554 Indigo/Navy
TEAL = (15, 118, 110)        # #0F766E Emerald-Teal (acento Auditor Líder)
BLUE = (29, 78, 216)         # #1D4ED8
GOLD = (245, 208, 128)       # #F5D080
GOLD_DARK = (180, 83, 9)     # #B45309
GREEN = (21, 128, 61)        # #15803D
ORANGE = (234, 88, 12)       # #EA580C
RED = (220, 38, 38)          # #DC2626
PURPLE = (109, 40, 217)      # #6D28D9
SLATE = (71, 85, 105)        # #475569
LIGHT_BG = (248, 250, 252)   # #F8FAFC
WHITE = (255, 255, 255)
BORDER = (203, 213, 225)


def _find_font_paths():
    candidates = [
        (r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\segoeuib.ttf"),
        (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"),
        (r"C:\Windows\Fonts\calibri.ttf", r"C:\Windows\Fonts\calibrib.ttf"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    for reg, bold in candidates:
        if os.path.exists(reg) and os.path.exists(bold):
            return reg, bold
    return None, None


FONT_REG_PATH, FONT_BOLD_PATH = _find_font_paths()


def _pil_font(size, bold=False):
    path = FONT_BOLD_PATH if bold else FONT_REG_PATH
    if path:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def _draw_centered_wrapped(draw, box, text, font, fill, line_spacing=4, max_chars=28):
    x0, y0, x1, y1 = box
    lines = []
    for paragraph in text.split('\n'):
        lines.extend(textwrap.wrap(paragraph, width=max_chars) or [''])
    line_heights = []
    for ln in lines:
        bbox = draw.textbbox((0, 0), ln, font=font)
        line_heights.append(bbox[3] - bbox[1])
    total_h = sum(line_heights) + line_spacing * max(0, len(lines) - 1)
    cur_y = y0 + (y1 - y0 - total_h) / 2
    for ln, lh in zip(lines, line_heights):
        bbox = draw.textbbox((0, 0), ln, font=font)
        w = bbox[2] - bbox[0]
        cur_x = x0 + (x1 - x0 - w) / 2
        draw.text((cur_x, cur_y), ln, font=font, fill=fill)
        cur_y += lh + line_spacing


def _new_canvas(title, subtitle=""):
    W, H = 1200, 640
    img = Image.new("RGB", (W, H), LIGHT_BG)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 86], fill=DARK)
    draw.rectangle([0, 86, W, 92], fill=TEAL)
    draw.rectangle([0, 92, W, 95], fill=GOLD)
    draw.text((32, 16), title, font=_pil_font(27, bold=True), fill=WHITE)
    if subtitle:
        draw.text((32, 52), subtitle, font=_pil_font(16, bold=False), fill=GOLD)
    draw.text(
        (32, H - 27),
        "ISO/IEC 27001:2022 Auditor Líder (PECB / IRCA) — Gráfica Didáctica",
        font=_pil_font(13),
        fill=SLATE,
    )
    return img, draw, W, H


# ==============================================================================
# 5 GENERADORES DE GRÁFICAS DIDÁCTICAS AUDITOR LÍDER (1200x640 PNG)
# ==============================================================================

def _gen_la_arquitectura_sgsi_auditor():
    img, draw, W, H = _new_canvas(
        "Día 1: Ecosistema de Certificación y Evidencias Obligatorias del SGSI",
        "Qué verifica el Auditor Líder en cada Cláusula (4–10) y Anexo A de ISO/IEC 27001:2022"
    )
    # Banda superior: Cadena de Confianza de Certificación
    draw.rounded_rectangle([36, 108, W - 36, 198], radius=12, fill=WHITE, outline=NAVY, width=2)
    draw.text((54, 115), "CADENA DE CERTIFICACIÓN INTERNACIONAL:", font=_pil_font(14, True), fill=NAVY)
    chain = [
        ("IAF", "Foro Internacional\nde Acreditación", DARK),
        ("Org. Acreditación", "UKAS / ANAB / INACAL\n(ISO/IEC 17011)", BLUE),
        ("Org. Certificación", "Emite Certificado\n(ISO 17021-1 + 27006)", TEAL),
        ("Auditor Líder", "Credencial Personal\n(ISO/IEC 17024)", ORANGE),
        ("Organización", "SGSI Certificado\n(ISO/IEC 27001:2022)", GREEN),
    ]
    cw = 198
    for i, (t, d, col) in enumerate(chain):
        cx = 52 + i * 224
        draw.rounded_rectangle([cx, 138, cx + cw, 190], radius=8, fill=col)
        _draw_centered_wrapped(draw, (cx + 4, 140, cx + cw - 4, 162), t, _pil_font(14, True), WHITE, max_chars=20)
        _draw_centered_wrapped(draw, (cx + 4, 161, cx + cw - 4, 188), d, _pil_font(11, False), GOLD if col == DARK else WHITE, max_chars=28)
        if i < len(chain) - 1:
            draw.polygon([(cx + cw + 4, 156), (cx + cw + 20, 164), (cx + cw + 4, 172)], fill=NAVY)

    # Cuadrícula de Cláusulas 4 a 10 + Anexo A (2 filas x 4 columnas)
    draw.text((36, 210), "MAPA DE EVIDENCIAS OBLIGATORIAS QUE AUDITAMOS EN EL SGSI (Cláusulas 4–10 + Anexo A):", font=_pil_font(15, True), fill=NAVY)
    cards = [
        ("Cl. 4 Contexto", "FODA / Cuestiones (incl. clima\nAmd1:2024), Partes Interesadas,\nAlcance Documentado (4.3)", BLUE),
        ("Cl. 5 Liderazgo", "Compromiso Alta Dirección,\nPolítica 5.2 (a–g) comunicada,\nRoles y CISO independiente", NAVY),
        ("Cl. 6 Planificación", "Metodología y Resultados Riesgos,\nPlan de Tratamiento, SoA (6.1.3 d),\nObjetivos (6.2) y Cambios (6.3)", ORANGE),
        ("Cl. 7 Soporte", "Recursos, Evidencias Competencia\n(7.2), Concienciación (7.3),\nControl Documental (7.5)", TEAL),
        ("Cl. 8 Operación", "Control operacional y terceros\n(8.1), Ejecución Riesgos (8.2)\ny Plan de Tratamiento (8.3)", GREEN),
        ("Cl. 9 Evaluación", "KPIs comparables (9.1),\nAuditoría Interna imparcial (9.2),\nRevisión por Dirección (9.3)", PURPLE),
        ("Cl. 10 Mejora", "Mejora continua (10.1),\nRegistros NC, Causa Raíz y\nEficacia Acción Correctiva (10.2)", RED),
        ("Anexo A (93)", "A.5 Org (37) • A.6 Pers (8)\nA.7 Fís (14) • A.8 Tec (34)\n11 Controles Nuevos 2022", DARK),
    ]
    bw, bh = 270, 164
    for idx, (ct, cd, col) in enumerate(cards):
        row = idx // 4
        col_i = idx % 4
        x0 = 36 + col_i * 286
        y0 = 238 + row * 182
        draw.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=12, fill=WHITE, outline=col, width=3)
        draw.rounded_rectangle([x0, y0, x0 + bw, y0 + 40], radius=10, fill=col)
        _draw_centered_wrapped(draw, (x0 + 6, y0 + 4, x0 + bw - 6, y0 + 36), ct, _pil_font(16, True), WHITE, max_chars=24)
        _draw_centered_wrapped(draw, (x0 + 10, y0 + 46, x0 + bw - 10, y0 + bh - 8), cd, _pil_font(13, False), DARK, max_chars=34)
    return img


def _gen_la_ciclo_auditoria_iso19011():
    img, draw, W, H = _new_canvas(
        "Día 2: Ciclo de Auditoría (ISO 19011 / 17021-1) y 7 Principios",
        "Del inicio y viabilidad hasta la decisión Go/No-Go en Etapa 1 y ejecución en Etapa 2"
    )
    # Parte superior: Flujo de 5 fases
    draw.text((38, 108), "FLUJO DEL PROCESO DE AUDITORÍA DE CERTIFICACIÓN:", font=_pil_font(16, True), fill=NAVY)
    phases = [
        ("1. INICIO", "Oferta, Equipo,\nViabilidad y\nContacto Inicial", NAVY),
        ("2. ETAPA 1", "Revisión Docs,\nAlcance, SoA,\n9.2 y 9.3", BLUE),
        ("GO / NO-GO", "Áreas de\npreocupación\n(máx. 6 meses)", ORANGE),
        ("3. ETAPA 2", "Apertura, Pruebas\nIn Situ/Virtual y\nEvidencia", TEAL),
        ("4. CIERRE", "Informe, PAC,\nRecomendación\ny Comité OC", GREEN),
    ]
    pw = 204
    for i, (pt, pd, col) in enumerate(phases):
        px = 38 + i * 229
        draw.rounded_rectangle([px, 138, px + pw, 294], radius=12, fill=WHITE, outline=col, width=3)
        draw.rounded_rectangle([px, 138, px + pw, 184], radius=10, fill=col)
        _draw_centered_wrapped(draw, (px + 6, 142, px + pw - 6, 180), pt, _pil_font(16, True), WHITE, max_chars=18)
        _draw_centered_wrapped(draw, (px + 10, 192, px + pw - 10, 286), pd, _pil_font(14, False), DARK, max_chars=22)
        if i < len(phases) - 1:
            draw.polygon([(px + pw + 4, 206), (px + pw + 21, 216), (px + pw + 4, 226)], fill=DARK)

    # Panel inferior izquierdo: Los 7 Principios ISO 19011
    draw.rounded_rectangle([38, 322, 770, 594], radius=14, fill=DARK, outline=GOLD, width=3)
    draw.text((58, 336), "LOS 7 PRINCIPIOS OBLIGATORIOS DE AUDITORÍA (ISO 19011:2018)", font=_pil_font(17, True), fill=GOLD)
    princ = [
        ("1. Integridad", "Ética, honestidad, imparcialidad y resistencia a presiones.", BLUE),
        ("2. Presentación Ecuánime", "Reportar veraz y exactamente hallazgos y obstáculos.", TEAL),
        ("3. Debido Cuidado", "Diligencia, juicio técnico y competencia del auditor.", GREEN),
        ("4. Confidencialidad", "Protección estricta de datos e información del auditado.", PURPLE),
        ("5. Independencia", "Sin conflicto de interés (Regla de 2 años en consultoría).", RED),
        ("6. Basado en Evidencia", "Conclusiones verificables mediante muestreo objetivo.", ORANGE),
        ("7. Basado en Riesgos", "Priorizar áreas críticas; garantía razonable, no absoluta.", BLUE),
    ]
    for idx, (pn, pd, col) in enumerate(princ):
        py = 370 + idx * 31
        draw.rounded_rectangle([58, py, 272, py + 25], radius=6, fill=col)
        _draw_centered_wrapped(draw, (60, py + 1, 270, py + 24), pn, _pil_font(13, True), WHITE, max_chars=26)
        draw.text((284, py + 3), pd, font=_pil_font(13, False), fill=WHITE)

    # Panel inferior derecho: Criterio Go/No-Go Etapa 1
    draw.rounded_rectangle([792, 322, W - 38, 594], radius=14, fill=WHITE, outline=ORANGE, width=3)
    draw.rounded_rectangle([792, 322, W - 38, 368], radius=12, fill=ORANGE)
    _draw_centered_wrapped(draw, (798, 326, W - 44, 364), "FILTRO CRÍTICO ETAPA 1", _pil_font(16, True), WHITE, max_chars=28)
    checks = [
        ("SI AVANZA (GO):", "Alcance, Política, Riesgos, SoA,\nAud. Interna (9.2) y Rev. Dir. (9.3)\ncompletos y coherentes.", GREEN),
        ("NO AVANZA (APLAZAR):", "Falta SoA, sin Auditoría Interna\no sin Revisión Dirección -> emitir\nÁreas de Preocupación.", RED),
    ]
    cy = 384
    for ct, cd, col in checks:
        draw.rounded_rectangle([810, cy, W - 56, cy + 92], radius=10, fill=LIGHT_BG, outline=col, width=2)
        draw.text((822, cy + 8), ct, font=_pil_font(14, True), fill=col)
        _draw_centered_wrapped(draw, (818, cy + 30, W - 64, cy + 86), cd, _pil_font(13, False), DARK, max_chars=38)
        cy += 104
    return img


def _gen_la_ejecucion_etapa2_evidencias():
    img, draw, W, H = _new_canvas(
        "Día 3: Triangulación de Evidencias y Ejecución Etapa 2 In Situ",
        "Cómo recolectar, corroborar y jerarquizar Evidencia Objetiva en campo y entornos virtuales"
    )
    # Izquierda: Triángulo de Triangulación de Evidencias
    cx = 310
    top = (cx, 155)
    left = (105, 490)
    right = (515, 490)
    draw.polygon([top, left, right], fill=(236, 253, 245), outline=TEAL, width=6)
    _draw_centered_wrapped(
        draw, (cx - 115, 315, cx + 115, 425),
        "EVIDENCIA\nOBJETIVA\nTRIANGULADA",
        _pil_font(21, True), DARK, max_chars=16
    )

    nodes = [
        (top[0], top[1] + 10, "1. OBSERVACIÓN DIRECTA\nY RE-EJECUCIÓN", TEAL),
        (left[0] + 45, left[1] - 6, "2. REGISTROS, LOGS\nY DOCUMENTOS", BLUE),
        (right[0] - 45, right[1] - 6, "3. ENTREVISTAS\n(PREGUNTAS ABIERTAS)", ORANGE),
    ]
    for nx, ny, lbl, col in nodes:
        draw.rounded_rectangle([nx - 122, ny - 30, nx + 122, ny + 30], radius=14, fill=col, outline=WHITE, width=3)
        _draw_centered_wrapped(draw, (nx - 116, ny - 26, nx + 116, ny + 26), lbl, _pil_font(13, True), WHITE, max_chars=26)

    # Nota inferior izquierda
    draw.rounded_rectangle([42, 536, 578, 594], radius=10, fill=DARK)
    _draw_centered_wrapped(
        draw, (50, 542, 570, 588),
        "REGLA DE ORO: Un testimonio verbal aislado NO basta para emitir NC.\nSiempre corroborar con rastro documental, logs o prueba en vivo.",
        _pil_font(12, True), GOLD, max_chars=74
    )

    # Derecha: Jerarquía de Fiabilidad + Reglas de Campo
    draw.text((612, 110), "JERARQUÍA DE FIABILIDAD DE LA EVIDENCIA:", font=_pil_font(17, True), fill=NAVY)
    levels = [
        ("NIVEL 1 — MÁXIMA FIABILIDAD", "Observación física directa del auditor y re-ejecución técnica\nen consola (ej. ver regla firewall en vivo o restaurar backup).", GREEN),
        ("NIVEL 2 — ALTA FIABILIDAD", "Evidencia externa e independiente (informe SOC 2, reporte\nPenTest de tercero, logs inmutables de SIEM / AWS CloudTrail).", BLUE),
        ("NIVEL 3 — FIABILIDAD MEDIA", "Registros internos generados por procesos del auditado\n(tickets Jira, actas RR.HH., matriz de riesgos, contratos).", ORANGE),
        ("NIVEL 4 — FIABILIDAD BAJA", "Declaraciones verbales en entrevista sin corroboración\n(sirven como pista o rastro de auditoría, nunca prueba única).", RED),
    ]
    ly = 144
    for lt, ld, col in levels:
        draw.rounded_rectangle([612, ly, W - 36, ly + 86], radius=10, fill=WHITE, outline=col, width=3)
        draw.rectangle([612, ly, 626, ly + 86], fill=col)
        draw.text((640, ly + 8), lt, font=_pil_font(14, True), fill=col)
        lines = ld.split('\n')
        ty = ly + 32
        for ln in lines:
            draw.text((640, ty), ln, font=_pil_font(13, False), fill=DARK)
            ty += 22
        ly += 96

    # Banda inferior derecha: Regla Sin Sorpresas
    draw.rounded_rectangle([612, 536, W - 36, 594], radius=10, fill=(239, 246, 255), outline=BLUE, width=2)
    _draw_centered_wrapped(
        draw, (620, 542, W - 44, 588),
        "REGLA 'SIN SORPRESAS': Validar hechos in situ con el responsable y\nrealizar reuniones diarias del equipo auditor antes del cierre.",
        _pil_font(12, True), NAVY, max_chars=74
    )
    return img


def _gen_la_hallazgos_cierre_certificacion():
    img, draw, W, H = _new_canvas(
        "Día 4: Hallazgos (A+B+C), Evaluación de PAC y Ciclo Trienal",
        "Clasificación de No Conformidades, Fórmula PECB y Ciclo de Certificación ISO/IEC 17021-1"
    )
    # Izquierda superior: Clasificación de Hallazgos
    draw.text((38, 108), "CLASIFICACIÓN DE HALLAZGOS:", font=_pil_font(16, True), fill=NAVY)
    halls = [
        ("NC MAYOR", "Falla sistémica o ausencia total.\nBLOQUEA certificación hasta\nverificar eficacia (Follow-up).", RED),
        ("NC MENOR", "Falla aislada o puntual.\nPermite avanzar con PAC\naceptado (verificar en Vig. 1).", ORANGE),
        ("OdM / DUDA", "Mejora sin prescribir solución.\nSin evidencia suficiente ->\nBeneficio de la Duda (NO NC).", TEAL),
    ]
    hw = 178
    for i, (ht, hd, col) in enumerate(halls):
        hx = 38 + i * 190
        draw.rounded_rectangle([hx, 136, hx + hw, 282], radius=12, fill=WHITE, outline=col, width=3)
        draw.rounded_rectangle([hx, 136, hx + hw, 174], radius=10, fill=col)
        _draw_centered_wrapped(draw, (hx + 4, 140, hx + hw - 4, 170), ht, _pil_font(15, True), WHITE, max_chars=16)
        _draw_centered_wrapped(draw, (hx + 8, 182, hx + hw - 8, 274), hd, _pil_font(12, False), DARK, max_chars=24)

    # Izquierda inferior: Fórmula A + B + C
    draw.rounded_rectangle([38, 304, 596, 592], radius=14, fill=DARK, outline=GOLD, width=3)
    draw.text((56, 318), "FÓRMULA PECB OBLIGATORIA DE NO CONFORMIDAD", font=_pil_font(16, True), fill=GOLD)
    abc = [
        ("A", "CRITERIO INFRINGIDO", "Cláusula exacta de ISO 27001, control Anexo A o política interna.", BLUE),
        ("B", "DECLARACIÓN DE FALLO", "Descripción clara y objetiva del incumplimiento (sin culpables).", ORANGE),
        ("C", "EVIDENCIA OBJETIVA", "Hechos verificables: fecha, activo, sistema, muestra (ej. 4 de 12).", GREEN),
    ]
    ay = 356
    for code, title, desc, col in abc:
        draw.rounded_rectangle([56, ay, 578, ay + 68], radius=10, fill=WHITE)
        draw.rounded_rectangle([56, ay, 108, ay + 68], radius=10, fill=col)
        _draw_centered_wrapped(draw, (56, ay, 108, ay + 68), code, _pil_font(22, True), WHITE, max_chars=3)
        draw.text((120, ay + 8), title, font=_pil_font(14, True), fill=col)
        _draw_centered_wrapped(draw, (118, ay + 28, 570, ay + 64), desc, _pil_font(13, False), DARK, max_chars=58)
        ay += 78

    # Derecha superior: Evaluación del PAC
    draw.rounded_rectangle([622, 108, W - 38, 336], radius=14, fill=WHITE, outline=BLUE, width=3)
    draw.rounded_rectangle([622, 108, W - 38, 148], radius=12, fill=BLUE)
    draw.text((640, 118), "EVALUACIÓN DEL PLAN DE ACCIÓN CORRECTIVA (PAC)", font=_pil_font(15, True), fill=WHITE)
    pac_steps = [
        ("1. Corrección", "Contener síntoma hoy (no cierra causa).", ORANGE),
        ("2. Causa Raíz", "5 Porqués / Ishikawa (no culpar personas).", PURPLE),
        ("3. Acción Correctiva", "Cambio de proceso + dueño + fecha.", BLUE),
        ("4. Eficacia", "Evidencia posterior de no recurrencia.", GREEN),
    ]
    py = 160
    for pt, pd, col in pac_steps:
        draw.rounded_rectangle([640, py, 822, py + 34], radius=8, fill=col)
        _draw_centered_wrapped(draw, (644, py + 2, 818, py + 32), pt, _pil_font(13, True), WHITE, max_chars=22)
        draw.text((834, py + 7), pd, font=_pil_font(13, False), fill=DARK)
        py += 42

    # Derecha inferior: Ciclo Trienal ISO 17021-1
    draw.rounded_rectangle([622, 356, W - 38, 592], radius=14, fill=WHITE, outline=TEAL, width=3)
    draw.rounded_rectangle([622, 356, W - 38, 396], radius=12, fill=TEAL)
    draw.text((640, 366), "CICLO TRIENAL DE CERTIFICACIÓN (ISO/IEC 17021-1)", font=_pil_font(15, True), fill=WHITE)

    years = [
        ("AÑO 0", "Inicial\nEtapa 1+2", NAVY),
        ("AÑO 1", "Vigilancia 1\n(<= 12 meses)", BLUE),
        ("AÑO 2", "Vigilancia 2\n(Muestra)", TEAL),
        ("AÑO 3", "Recertif.\nSGSI Total", GREEN),
    ]
    yw = 116
    for i, (yt, yd, col) in enumerate(years):
        yx = 640 + i * 128
        draw.rounded_rectangle([yx, 414, yx + yw, 514], radius=10, fill=col)
        _draw_centered_wrapped(draw, (yx + 4, 420, yx + yw - 4, 450), yt, _pil_font(15, True), GOLD, max_chars=10)
        _draw_centered_wrapped(draw, (yx + 4, 452, yx + yw - 4, 508), yd, _pil_font(12, False), WHITE, max_chars=14)
        if i < 3:
            draw.polygon([(yx + yw + 2, 458), (yx + yw + 10, 464), (yx + yw + 2, 470)], fill=DARK)

    draw.rounded_rectangle([640, 526, W - 56, 580], radius=8, fill=(254, 243, 199), outline=GOLD_DARK, width=2)
    _draw_centered_wrapped(
        draw, (646, 530, W - 62, 576),
        "El equipo auditor SOLO RECOMIENDA -> el Comité del OC decide\nemitir, suspender (máx. 6 meses) o retirar el certificado.",
        _pil_font(12, True), DARK, max_chars=72
    )
    return img


def _gen_la_estrategia_examen_auditor():
    img, draw, W, H = _new_canvas(
        "Día 5: Ruta ISO/IEC 17024 y Matriz de Decisión para el Examen",
        "Progresión de credenciales PECB y respuestas exactas ante los 6 dilemas clásicos"
    )
    # Banda superior: Ruta de Certificación Personal ISO 17024
    draw.rounded_rectangle([36, 108, W - 36, 212], radius=12, fill=WHITE, outline=NAVY, width=2)
    draw.text((54, 116), "RUTA DE CREDENCIALES PERSONALES PECB (ISO/IEC 17024):", font=_pil_font(15, True), fill=NAVY)
    creds = [
        ("1. Provisional Auditor", "Aprobar examen oficial\n(Sin requisito de horas)", SLATE),
        ("2. Auditor", "2 años exp. laboral +\n200 h de auditoría", BLUE),
        ("3. Lead Auditor", "5 años exp. laboral +\n300 h (liderando equipos)", TEAL),
        ("4. Master", "10 años exp. + 500 h\n(Aud. + Implementación)", PURPLE),
    ]
    cw = 250
    for i, (ct, cd, col) in enumerate(creds):
        cx = 54 + i * 278
        draw.rounded_rectangle([cx, 142, cx + cw, 202], radius=10, fill=col)
        _draw_centered_wrapped(draw, (cx + 6, 145, cx + cw - 6, 170), ct, _pil_font(15, True), WHITE, max_chars=26)
        _draw_centered_wrapped(draw, (cx + 6, 170, cx + cw - 6, 198), cd, _pil_font(12, False), GOLD if i == 2 else WHITE, max_chars=30)
        if i < 3:
            draw.polygon([(cx + cw + 6, 164), (cx + cw + 22, 172), (cx + cw + 6, 180)], fill=NAVY)

    # Matriz de 6 Dilemas Clásicos (2 columnas x 3 filas)
    draw.text((36, 224), "MATRIZ DE DECISIÓN RÁPIDA ANTE LOS 6 DILEMAS CLÁSICOS DEL EXAMEN:", font=_pil_font(16, True), fill=NAVY)
    dilemmas = [
        ("1. Conflicto de Interés", "Diste consultoría al cliente hace < 2 años.", "Rechazar / retirarse del equipo (Regla 2 años ISO 17021-1).", RED),
        ("2. Presión en Reunión Cierre", "Gerente exige borrar NC Mayor demostrada.", "Mantener NC con evidencia, registrar desacuerdo y derivar a Apelaciones.", ORANGE),
        ("3. Obstrucción en Etapa 2", "Ocultan logs o cancelan entrevistas.", "1) Dialogar -> 2) Escalar Alta Dirección -> 3) Suspender con acta.", PURPLE),
        ("4. Rumor / Evidencia Verbal", "Un empleado reporta fallo sin documentos.", "Buscar rastro objetivo; si no se corrobora -> Beneficio de la Duda.", BLUE),
        ("5. Solicitud de Consultoría", "Auditado pide cómo configurar un control.", "Declinar con cortesía; el auditor evalúa conformidad, NO implementa.", TEAL),
        ("6. Uso de Informe / Terceros", "Un cliente externo pide copia del informe.", "Rechazar por Confidencialidad; el informe pertenece al auditado.", GREEN),
    ]
    dw, dh = 550, 108
    for idx, (dt, esc, acc, col) in enumerate(dilemmas):
        col_i = idx % 2
        row_i = idx // 2
        dx = 36 + col_i * 578
        dy = 254 + row_i * 118
        draw.rounded_rectangle([dx, dy, dx + dw, dy + dh], radius=12, fill=WHITE, outline=col, width=3)
        draw.rectangle([dx, dy, dx + 14, dy + dh], fill=col)
        draw.text((dx + 26, dy + 8), dt, font=_pil_font(15, True), fill=col)
        draw.text((dx + 26, dy + 33), f"Escenario: {esc}", font=_pil_font(13, False), fill=SLATE)
        draw.rounded_rectangle([dx + 24, dy + 56, dx + dw - 14, dy + dh - 8], radius=8, fill=LIGHT_BG)
        draw.text((dx + 32, dy + 64), f"Acción: {acc}", font=_pil_font(13, True), fill=DARK)
    return img


LA_GRAPHIC_GENERATORS = {
    "la_arquitectura_sgsi_auditor": _gen_la_arquitectura_sgsi_auditor,
    "la_ciclo_auditoria_iso19011": _gen_la_ciclo_auditoria_iso19011,
    "la_ejecucion_etapa2_evidencias": _gen_la_ejecucion_etapa2_evidencias,
    "la_hallazgos_cierre_certificacion": _gen_la_hallazgos_cierre_certificacion,
    "la_estrategia_examen_auditor": _gen_la_estrategia_examen_auditor,
}


def ensure_la_didactic_graphic(grafica_key, force=False):
    os.makedirs(SLIDES_IMG_DIR, exist_ok=True)
    out_path = os.path.join(SLIDES_IMG_DIR, f"{grafica_key}.png")
    if force or not os.path.exists(out_path):
        gen = LA_GRAPHIC_GENERATORS.get(grafica_key)
        if not gen:
            return None
        img = gen()
        img.save(out_path, format="PNG", optimize=True)
    return out_path


def ensure_all_la_graphics(force=False):
    paths = {}
    for k in LA_GRAPHIC_GENERATORS:
        paths[k] = ensure_la_didactic_graphic(k, force=force)
    return paths


# ==============================================================================
# EXPORTADOR NATIVO A POWERPOINT (.PPTX) AUDITOR LÍDER CON NOTAS DEL CAPACITADOR
# ==============================================================================

def _format_la_trainer_notes(slide_data, slide_num, total_slides):
    g = slide_data.get("guia_capacitador", {})
    return (
        f"GUÍA DEL CAPACITADOR AUDITOR LÍDER — Diapositiva {slide_num}/{total_slides}\n"
        f"==========================================================\n"
        f"TIEMPO SUGERIDO: {g.get('tiempo_min', '10 min')}\n\n"
        f"GUION DE EXPOSICIÓN:\n{g.get('guion', '')}\n\n"
        f"PREGUNTA DINAMIZADORA PARA EL GRUPO:\n{g.get('pregunta_dinamizadora', '')}\n\n"
        f"TIP CLAVE DE EXAMEN PECB / IRCA:\n{g.get('tip_examen', '')}\n"
    )


def _add_rect(slide, left, top, width, height, rgb_tuple, border_rgb=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(*rgb_tuple)
    if border_rgb:
        shape.line.color.rgb = RGBColor(*border_rgb)
    else:
        shape.line.fill.background()
    return shape


def build_la_module_pptx(modulo_id):
    """Genera un paquete .pptx completo (16:9) para un módulo de ISO 27001 Auditor Líder."""
    deck = LEAD_AUDITOR_SLIDE_DECKS[modulo_id]
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    slides_list = deck["slides"]
    total_slides = len(slides_list) + 1  # +1 lámina final de Guía Rápida del Capacitador

    for idx, s in enumerate(slides_list, start=1):
        slide = prs.slides.add_slide(blank_layout)
        tipo = s["tipo"]

        if tipo == "portada":
            _add_rect(slide, Inches(0), Inches(0), Inches(9.55), Inches(7.5), DARK)
            _add_rect(slide, Inches(9.55), Inches(0), Inches(0.12), Inches(7.5), GOLD)
            _add_rect(slide, Inches(9.67), Inches(0), Inches(3.663), Inches(7.5), TEAL)
            _add_rect(slide, Inches(0.7), Inches(0.75), Inches(4.0), Inches(0.45), TEAL)

            tb_badge = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(3.8), Inches(0.4))
            p = tb_badge.text_frame.paragraphs[0]
            p.text = f"PAQUETE {deck['paquete_num']}  •  AUDITOR LÍDER"
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = RGBColor(*WHITE)

            tb_title = slide.shapes.add_textbox(Inches(0.7), Inches(1.5), Inches(8.3), Inches(2.0))
            tf = tb_title.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = s["titulo"]
            p.font.size = Pt(34)
            p.font.bold = True
            p.font.color.rgb = RGBColor(*WHITE)

            p2 = tf.add_paragraph()
            p2.text = s["subtitulo"]
            p2.font.size = Pt(17)
            p2.font.color.rgb = RGBColor(*GOLD)
            p2.space_before = Pt(10)

            tb_ag = slide.shapes.add_textbox(Inches(0.7), Inches(3.85), Inches(8.35), Inches(2.9))
            tf_ag = tb_ag.text_frame
            tf_ag.word_wrap = True
            p_h = tf_ag.paragraphs[0]
            p_h.text = "Contenido de este paquete:"
            p_h.font.size = Pt(15)
            p_h.font.bold = True
            p_h.font.color.rgb = RGBColor(*GOLD)
            for pt_txt in s["puntos"]:
                pr = tf_ag.add_paragraph()
                pr.text = f"•  {pt_txt}"
                pr.font.size = Pt(14.5)
                pr.font.color.rgb = RGBColor(*WHITE)
                pr.space_before = Pt(6)

            tb_side = slide.shapes.add_textbox(Inches(9.95), Inches(1.2), Inches(3.15), Inches(5.4))
            tf_s = tb_side.text_frame
            tf_s.word_wrap = True
            for label, val in [
                ("CERTIFICACIÓN", "ISO/IEC 27001:2022\nAuditor Líder (PECB/IRCA)"),
                ("MÓDULO", deck["modulo_num"]),
                ("NORMAS CLAVE", deck["normas_clave"]),
                ("DURACIÓN ESTIMADA", deck["duracion_total"]),
                ("INCLUYE", "Gráfica didáctica,\ncasos prácticos y\nGuía del Capacitador"),
            ]:
                p_l = tf_s.add_paragraph()
                p_l.text = label
                p_l.font.size = Pt(11)
                p_l.font.bold = True
                p_l.font.color.rgb = RGBColor(*GOLD)
                p_l.space_before = Pt(12)
                p_v = tf_s.add_paragraph()
                p_v.text = val
                p_v.font.size = Pt(13.5)
                p_v.font.bold = True
                p_v.font.color.rgb = RGBColor(*WHITE)

        else:
            _add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), LIGHT_BG)
            _add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.12), DARK)
            _add_rect(slide, Inches(0), Inches(1.12), Inches(13.333), Inches(0.07), TEAL)
            _add_rect(slide, Inches(0), Inches(1.19), Inches(13.333), Inches(0.04), GOLD)

            tb_h = slide.shapes.add_textbox(Inches(0.5), Inches(0.14), Inches(10.5), Inches(0.92))
            tf_h = tb_h.text_frame
            tf_h.word_wrap = True
            p1 = tf_h.paragraphs[0]
            p1.text = s["titulo"]
            p1.font.size = Pt(23)
            p1.font.bold = True
            p1.font.color.rgb = RGBColor(*WHITE)
            p2 = tf_h.add_paragraph()
            p2.text = s["subtitulo"]
            p2.font.size = Pt(12.5)
            p2.font.color.rgb = RGBColor(*GOLD)

            badge_map = {
                "contenido": ("CONCEPTOS", BLUE),
                "grafica": ("GRÁFICA DIDÁCTICA", TEAL),
                "ejemplo": ("CASO PRÁCTICO", GREEN),
                "taller": ("TALLER AUDITORÍA", ORANGE),
                "cierre": ("CLAVES EXAMEN", PURPLE),
            }
            b_lbl, b_col = badge_map.get(tipo, ("MÓDULO", TEAL))
            badge_shape = _add_rect(slide, Inches(11.05), Inches(0.32), Inches(1.95), Inches(0.45), b_col)
            bp = badge_shape.text_frame.paragraphs[0]
            bp.text = b_lbl
            bp.alignment = PP_ALIGN.CENTER
            bp.font.size = Pt(11)
            bp.font.bold = True
            bp.font.color.rgb = RGBColor(*WHITE)

            if tipo == "grafica" and s.get("grafica_key"):
                img_path = ensure_la_didactic_graphic(s["grafica_key"])
                if img_path and os.path.exists(img_path):
                    slide.shapes.add_picture(img_path, Inches(0.45), Inches(1.42), width=Inches(8.2))
                _add_rect(slide, Inches(8.85), Inches(1.42), Inches(4.05), Inches(5.4), WHITE, border_rgb=BORDER)
                tb_p = slide.shapes.add_textbox(Inches(9.0), Inches(1.55), Inches(3.75), Inches(5.15))
                tf_p = tb_p.text_frame
                tf_p.word_wrap = True
                ph = tf_p.paragraphs[0]
                ph.text = "Claves visuales:"
                ph.font.size = Pt(15)
                ph.font.bold = True
                ph.font.color.rgb = RGBColor(*TEAL)
                for pt_txt in s["puntos"]:
                    pr = tf_p.add_paragraph()
                    pr.text = f"• {pt_txt}"
                    pr.font.size = Pt(12)
                    pr.font.color.rgb = RGBColor(*DARK)
                    pr.space_before = Pt(8)
            else:
                top_y = 1.45
                if tipo == "ejemplo" and s.get("ejemplo_escenario"):
                    _add_rect(slide, Inches(0.55), Inches(top_y), Inches(12.23), Inches(1.02), (236, 253, 245), border_rgb=TEAL)
                    tb_sc = slide.shapes.add_textbox(Inches(0.75), Inches(top_y + 0.08), Inches(11.85), Inches(0.88))
                    tf_sc = tb_sc.text_frame
                    tf_sc.word_wrap = True
                    psc = tf_sc.paragraphs[0]
                    psc.text = f"Escenario real de auditoría: {s['ejemplo_escenario']}"
                    psc.font.size = Pt(13.5)
                    psc.font.bold = True
                    psc.font.color.rgb = RGBColor(*TEAL)
                    top_y += 1.18

                box_h = 6.82 - top_y
                _add_rect(slide, Inches(0.55), Inches(top_y), Inches(12.23), Inches(box_h), WHITE, border_rgb=BORDER)
                tb_body = slide.shapes.add_textbox(Inches(0.8), Inches(top_y + 0.16), Inches(11.75), Inches(box_h - 0.28))
                tf_b = tb_body.text_frame
                tf_b.word_wrap = True
                for i_pt, pt_txt in enumerate(s["puntos"]):
                    pr = tf_b.paragraphs[0] if i_pt == 0 else tf_b.add_paragraph()
                    pr.text = f"•  {pt_txt}"
                    pr.font.size = Pt(15 if len(s["puntos"]) <= 5 else 13.5)
                    pr.font.color.rgb = RGBColor(*DARK)
                    pr.space_before = Pt(0 if i_pt == 0 else 10)

            tb_f = slide.shapes.add_textbox(Inches(0.5), Inches(7.02), Inches(12.33), Inches(0.35))
            pf = tb_f.text_frame.paragraphs[0]
            pf.text = (
                f"ISO/IEC 27001:2022 Auditor Líder (PECB/IRCA)  |  Paquete {deck['paquete_num']}: {deck['titulo']}  |  "
                f"Diapositiva {idx}/{total_slides}  |  (Ver Notas del Orador para Guía del Capacitador)"
            )
            pf.font.size = Pt(10)
            pf.font.color.rgb = RGBColor(*SLATE)

        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = _format_la_trainer_notes(s, idx, total_slides)

    # Lámina final: Guía Rápida del Capacitador (Tabla Resumen de Facilitación)
    s_guide = prs.slides.add_slide(blank_layout)
    _add_rect(s_guide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), LIGHT_BG)
    _add_rect(s_guide, Inches(0), Inches(0), Inches(13.333), Inches(1.12), DARK)
    _add_rect(s_guide, Inches(0), Inches(1.12), Inches(13.333), Inches(0.07), TEAL)
    _add_rect(s_guide, Inches(0), Inches(1.19), Inches(13.333), Inches(0.04), GOLD)

    tb_gh = s_guide.shapes.add_textbox(Inches(0.5), Inches(0.14), Inches(12.3), Inches(0.92))
    tf_gh = tb_gh.text_frame
    p1 = tf_gh.paragraphs[0]
    p1.text = f"Guía del Capacitador — Resumen de Facilitación (Paquete {deck['paquete_num']} · {deck['modulo_num']})"
    p1.font.size = Pt(22)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(*WHITE)
    p2 = tf_gh.add_paragraph()
    p2.text = f"Duración recomendada: {deck['duracion_total']}  |  Objetivo: {deck['objetivo_capacitacion']}"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = RGBColor(*GOLD)

    rows = len(slides_list) + 1
    table_shape = s_guide.shapes.add_table(rows, 4, Inches(0.45), Inches(1.42), Inches(12.43), Inches(5.45))
    table = table_shape.table
    table.columns[0].width = Inches(0.95)
    table.columns[1].width = Inches(3.2)
    table.columns[2].width = Inches(4.35)
    table.columns[3].width = Inches(3.93)

    headers = ["Tiempo", "Lámina", "Pregunta Dinamizadora", "Tip de Examen PECB/IRCA"]
    for c_i, h_txt in enumerate(headers):
        cell = table.cell(0, c_i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(*TEAL)
        p = cell.text_frame.paragraphs[0]
        p.text = h_txt
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = RGBColor(*WHITE)

    for r_i, sl in enumerate(slides_list, start=1):
        g = sl.get("guia_capacitador", {})
        vals = [g.get("tiempo_min", ""), sl["titulo"], g.get("pregunta_dinamizadora", ""), g.get("tip_examen", "")]
        for c_i, val in enumerate(vals):
            cell = table.cell(r_i, c_i)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(*(WHITE if r_i % 2 == 1 else (241, 245, 249)))
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(9.5)
            p.font.color.rgb = RGBColor(*DARK)

    buf = io.BytesIO()
    prs.save(buf)
    buf.seek(0)
    return buf


# ==============================================================================
# EXPORTADOR A PDF (APAISADO + GUÍA DEL CAPACITADOR) CON FPDF2
# ==============================================================================

class _LeadAuditorSlidePDF(FPDF):
    def __init__(self):
        super().__init__(orientation="L", unit="mm", format="A4")
        self.set_auto_page_break(auto=False)
        self.font_family_name = "Helvetica"
        if FONT_REG_PATH and FONT_BOLD_PATH:
            try:
                self.add_font("UI", "", FONT_REG_PATH)
                self.add_font("UI", "B", FONT_BOLD_PATH)
                self.font_family_name = "UI"
            except Exception:
                pass


def _safe_txt(pdf_obj, txt):
    if pdf_obj.font_family_name == "UI":
        return txt
    repl = {"™": "(TM)", "•": "-", "→": "->", "≥": ">=", "≤": "<=", "—": "-", "×": "x"}
    for k, v in repl.items():
        txt = txt.replace(k, v)
    return txt.encode("latin-1", "replace").decode("latin-1")


def build_la_module_pdf(modulo_id, incluir_guia=True):
    """Genera un PDF apaisado del paquete de diapositivas Auditor Líder con o sin Guía del Capacitador."""
    deck = LEAD_AUDITOR_SLIDE_DECKS[modulo_id]
    pdf = _LeadAuditorSlidePDF()
    ff = pdf.font_family_name
    slides_list = deck["slides"]
    total = len(slides_list)

    for idx, s in enumerate(slides_list, start=1):
        pdf.add_page()
        tipo = s["tipo"]
        g = s.get("guia_capacitador", {})
        slide_h = 142 if incluir_guia else 198

        if tipo == "portada":
            pdf.set_fill_color(*DARK)
            pdf.rect(0, 0, 212, slide_h, "F")
            pdf.set_fill_color(*GOLD)
            pdf.rect(212, 0, 2.5, slide_h, "F")
            pdf.set_fill_color(*TEAL)
            pdf.rect(214.5, 0, 82.5, slide_h, "F")

            pdf.set_fill_color(*TEAL)
            pdf.rect(14, 11, 86, 9, "F")
            pdf.set_xy(14, 12.5)
            pdf.set_font(ff, "B", 9.5)
            pdf.set_text_color(*WHITE)
            pdf.cell(86, 6, _safe_txt(pdf, f"PAQUETE {deck['paquete_num']}  •  AUDITOR LÍDER"), align="C")

            pdf.set_xy(14, 26)
            pdf.set_font(ff, "B", 20.5)
            pdf.set_text_color(*WHITE)
            pdf.multi_cell(190, 9.5, _safe_txt(pdf, s["titulo"]))

            pdf.set_x(14)
            pdf.set_font(ff, "", 11)
            pdf.set_text_color(*GOLD)
            pdf.multi_cell(190, 6.2, _safe_txt(pdf, s["subtitulo"]))

            pdf.ln(3.5)
            pdf.set_font(ff, "", 10)
            pdf.set_text_color(*WHITE)
            for pt_txt in s["puntos"]:
                pdf.set_x(16)
                pdf.multi_cell(186, 5.8, _safe_txt(pdf, f"•  {pt_txt}"))

            pdf.set_xy(221, 14)
            for lbl, val in [
                ("CERTIFICACIÓN", "ISO/IEC 27001:2022 Auditor Líder"),
                ("MÓDULO", deck["modulo_num"]),
                ("NORMAS CLAVE", deck["normas_clave"]),
                ("DURACIÓN", deck["duracion_total"]),
                ("CONTENIDO", "Gráfica + Casos + Guía"),
            ]:
                pdf.set_x(221)
                pdf.set_font(ff, "B", 8)
                pdf.set_text_color(*GOLD)
                pdf.cell(70, 4.5, _safe_txt(pdf, lbl), ln=1)
                pdf.set_x(221)
                pdf.set_font(ff, "B", 9.3)
                pdf.set_text_color(*WHITE)
                pdf.multi_cell(70, 5, _safe_txt(pdf, val))
                pdf.ln(2)
        else:
            pdf.set_fill_color(*LIGHT_BG)
            pdf.rect(0, 0, 297, slide_h, "F")
            pdf.set_fill_color(*DARK)
            pdf.rect(0, 0, 297, 24, "F")
            pdf.set_fill_color(*TEAL)
            pdf.rect(0, 24, 297, 1.5, "F")
            pdf.set_fill_color(*GOLD)
            pdf.rect(0, 25.5, 297, 0.8, "F")

            pdf.set_xy(10, 3.8)
            pdf.set_font(ff, "B", 15)
            pdf.set_text_color(*WHITE)
            pdf.cell(232, 8.2, _safe_txt(pdf, s["titulo"]), ln=1)
            pdf.set_x(10)
            pdf.set_font(ff, "", 9.2)
            pdf.set_text_color(*GOLD)
            pdf.cell(232, 5.8, _safe_txt(pdf, s["subtitulo"]))

            badge_map = {
                "contenido": ("CONCEPTOS", BLUE),
                "grafica": ("GRÁFICA", TEAL),
                "ejemplo": ("CASO PRÁCTICO", GREEN),
                "taller": ("TALLER", ORANGE),
                "cierre": ("CLAVES EXAMEN", PURPLE),
            }
            b_lbl, b_col = badge_map.get(tipo, ("MÓDULO", TEAL))
            pdf.set_fill_color(*b_col)
            pdf.rect(246, 6.5, 42, 10, "F")
            pdf.set_xy(246, 8)
            pdf.set_font(ff, "B", 8.8)
            pdf.set_text_color(*WHITE)
            pdf.cell(42, 7, _safe_txt(pdf, b_lbl), align="C")

            if tipo == "grafica" and s.get("grafica_key"):
                img_path = ensure_la_didactic_graphic(s["grafica_key"])
                img_w = 186 if incluir_guia else 205
                if img_path and os.path.exists(img_path):
                    pdf.image(img_path, x=10, y=31, w=img_w)
                rx = 10 + img_w + 5
                rw = 287 - rx
                pdf.set_fill_color(*WHITE)
                pdf.set_draw_color(*BORDER)
                pdf.rect(rx, 31, rw, slide_h - 36, "DF")
                pdf.set_xy(rx + 4, 34)
                pdf.set_font(ff, "B", 10)
                pdf.set_text_color(*TEAL)
                pdf.cell(rw - 8, 6, _safe_txt(pdf, "Claves visuales:"), ln=1)
                pdf.set_font(ff, "", 8.5)
                pdf.set_text_color(*DARK)
                for pt_txt in s["puntos"]:
                    pdf.set_x(rx + 4)
                    pdf.multi_cell(rw - 8, 4.6, _safe_txt(pdf, f"• {pt_txt}"))
                    pdf.ln(1.1)
            else:
                cur_y = 30.5
                if tipo == "ejemplo" and s.get("ejemplo_escenario"):
                    pdf.set_fill_color(236, 253, 245)
                    pdf.set_draw_color(*TEAL)
                    pdf.rect(10, cur_y, 277, 19, "DF")
                    pdf.set_xy(14, cur_y + 2)
                    pdf.set_font(ff, "B", 9.1)
                    pdf.set_text_color(*TEAL)
                    pdf.multi_cell(269, 4.9, _safe_txt(pdf, f"Escenario real: {s['ejemplo_escenario']}"))
                    cur_y += 21.5

                pdf.set_fill_color(*WHITE)
                pdf.set_draw_color(*BORDER)
                pdf.rect(10, cur_y, 277, slide_h - cur_y - 4.5, "DF")
                pdf.set_xy(15, cur_y + 3.5)
                n_pts = len(s["puntos"])
                font_sz = 9.5 if (n_pts <= 5 and incluir_guia) else (8.4 if incluir_guia else 10.2)
                line_h = 5.1 if (n_pts <= 5 and incluir_guia) else (4.4 if incluir_guia else 6.8)
                pdf.set_font(ff, "", font_sz)
                pdf.set_text_color(*DARK)
                for pt_txt in s["puntos"]:
                    pdf.set_x(15)
                    pdf.multi_cell(267, line_h, _safe_txt(pdf, f"•  {pt_txt}"))
                    pdf.ln(1.2 if incluir_guia else 2.2)

        if incluir_guia:
            gy = 145
            pdf.set_fill_color(255, 251, 235)
            pdf.set_draw_color(*GOLD_DARK)
            pdf.rect(10, gy, 277, 56, "DF")

            pdf.set_fill_color(*DARK)
            pdf.rect(10, gy, 277, 7.5, "F")
            pdf.set_xy(13, gy + 1)
            pdf.set_font(ff, "B", 8.8)
            pdf.set_text_color(*GOLD)
            pdf.cell(
                202, 5.5,
                _safe_txt(pdf, f"GUÍA DEL CAPACITADOR AUDITOR LÍDER — Lámina {idx}/{total}  |  Tiempo: {g.get('tiempo_min', '10 min')}")
            )
            pdf.set_xy(215, gy + 1)
            pdf.set_text_color(*WHITE)
            pdf.cell(69, 5.5, _safe_txt(pdf, f"Paquete {deck['paquete_num']} · {deck['modulo_num']}"), align="R")

            pdf.set_xy(13, gy + 9.5)
            pdf.set_font(ff, "B", 8.4)
            pdf.set_text_color(*DARK)
            pdf.cell(152, 4.4, _safe_txt(pdf, "Guion de exposición:"), ln=1)
            pdf.set_x(13)
            pdf.set_font(ff, "", 8.1)
            pdf.set_text_color(*SLATE)
            pdf.multi_cell(152, 4.2, _safe_txt(pdf, g.get("guion", "")))

            pdf.set_draw_color(*GOLD)
            pdf.line(169, gy + 9, 169, gy + 54)

            pdf.set_xy(173, gy + 9.5)
            pdf.set_font(ff, "B", 8.4)
            pdf.set_text_color(*TEAL)
            pdf.cell(111, 4.4, _safe_txt(pdf, "Pregunta dinamizadora:"), ln=1)
            pdf.set_x(173)
            pdf.set_font(ff, "", 8.0)
            pdf.set_text_color(*DARK)
            pdf.multi_cell(111, 4.0, _safe_txt(pdf, g.get("pregunta_dinamizadora", "")))

            pdf.set_xy(173, gy + 32)
            pdf.set_font(ff, "B", 8.4)
            pdf.set_text_color(*ORANGE)
            pdf.cell(111, 4.4, _safe_txt(pdf, "Tip de examen PECB/IRCA:"), ln=1)
            pdf.set_x(173)
            pdf.set_font(ff, "", 8.0)
            pdf.set_text_color(*DARK)
            pdf.multi_cell(111, 4.0, _safe_txt(pdf, g.get("tip_examen", "")))

        pdf.set_xy(10, 203)
        pdf.set_font(ff, "", 7.5)
        pdf.set_text_color(*SLATE)
        pdf.cell(
            277, 4,
            _safe_txt(pdf, f"ISO/IEC 27001:2022 Auditor Líder (PECB/IRCA) — {deck['modulo_num']}: {deck['titulo']} — Página {idx} de {total}"),
            align="C"
        )

    raw_bytes = bytes(pdf.output())
    return io.BytesIO(raw_bytes)


def build_la_all_packages_zip(formato="pptx", incluir_guia=True):
    """Empaqueta los 5 módulos de Auditor Líder en un archivo ZIP en formato PPTX o PDF."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for mod_id, deck in LEAD_AUDITOR_SLIDE_DECKS.items():
            if formato == "pptx":
                data = build_la_module_pptx(mod_id).getvalue()
                fname = f"{deck['archivo_base']}.pptx"
            else:
                data = build_la_module_pdf(mod_id, incluir_guia=incluir_guia).getvalue()
                sufijo = "_con_Guia_Capacitador" if incluir_guia else "_Solo_Diapositivas"
                fname = f"{deck['archivo_base']}{sufijo}.pdf"
            zf.writestr(fname, data)
    buf.seek(0)
    return buf
