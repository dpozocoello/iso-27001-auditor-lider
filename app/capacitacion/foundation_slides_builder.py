"""
Motor de generación de Gráficas Didácticas (PNG), Presentaciones PowerPoint (.pptx)
y Documentos PDF (.pdf) con Guía del Capacitador para ISO/IEC 27001:2022 Foundation (I27001F™).
"""
import io
import math
import os
import sys
import textwrap
import zipfile
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt
from fpdf import FPDF

from .data_foundation_slides import FOUNDATION_SLIDE_DECKS

# Directorio de caché para las gráficas didácticas PNG (usadas en Web, PPTX y PDF)
if getattr(sys, 'frozen', False):
    SLIDES_IMG_DIR = os.path.join(sys._MEIPASS, 'app', 'static', 'capacitacion', 'slides_img')
else:
    SLIDES_IMG_DIR = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), 'static', 'capacitacion', 'slides_img'
    )

# Paleta Corporativa ISO 27001 Foundation (CertiProf-inspired)
NAVY = (11, 27, 58)         # #0B1B3A
BLUE = (29, 92, 168)        # #1D5CA8
SKY = (56, 139, 253)        # #388BFD
GOLD = (232, 201, 155)      # #E8C99B
GOLD_DARK = (180, 128, 45)  # #B4802D
GREEN = (25, 135, 84)       # #198754
TEAL = (13, 148, 136)       # #0D9488
ORANGE = (234, 88, 12)      # #EA580C
RED = (220, 53, 69)         # #DC3545
PURPLE = (111, 66, 193)     # #6F42C1
SLATE = (71, 85, 105)       # #475569
LIGHT_BG = (248, 250, 252)  # #F8FAFC
WHITE = (255, 255, 255)
BORDER = (203, 213, 225)


def _find_font_paths():
    """Encuentra fuentes TrueType Unicode (Windows Segoe UI / Arial o fallback)."""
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


def _draw_centered_wrapped(draw, box, text, font, fill, line_spacing=4, max_chars=24):
    """Dibuja texto envuelto y centrado dentro de un rectángulo (x0, y0, x1, y1)."""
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
    # Marco y barra superior
    draw.rectangle([0, 0, W, 86], fill=NAVY)
    draw.rectangle([0, 86, W, 92], fill=GOLD)
    draw.text((32, 16), title, font=_pil_font(28, bold=True), fill=WHITE)
    if subtitle:
        draw.text((32, 52), subtitle, font=_pil_font(17, bold=False), fill=GOLD)
    # Pie sutil
    draw.text((32, H - 28), "ISO/IEC 27001:2022 Foundation (I27001F) — Gráfica Didáctica", font=_pil_font(13), fill=SLATE)
    return img, draw, W, H


# ==============================================================================
# 11 GENERADORES DE GRÁFICAS DIDÁCTICAS (PIL)
# ==============================================================================

def _gen_timeline_iso27001():
    img, draw, W, H = _new_canvas(
        "Evolución Histórica de ISO/IEC 27001 y Familia 27000",
        "Desde el estándar británico BS 7799 hasta ISO/IEC 27001:2022"
    )
    # Línea central de tiempo
    y_line = 250
    draw.line([(70, y_line), (W - 70, y_line)], fill=BLUE, width=8)
    draw.polygon([(W - 70, y_line - 14), (W - 42, y_line), (W - 70, y_line + 14)], fill=BLUE)

    milestones = [
        ("1995/98", "BS 7799", "Parte 1 (guía) y\nParte 2 (certificable)", SLATE),
        ("2002", "BS 7799-2", "Enfoque por procesos\n(PHVA / ISO 9001)", TEAL),
        ("2005", "ISO 27001:2005", "1ra edición ISO/IEC\n133 controles", BLUE),
        ("2013", "ISO 27001:2013", "Adopta Anexo SL\n114 controles (14 dom.)", PURPLE),
        ("2022", "ISO 27001:2022", "Ciberseguridad y privacidad\n93 controles (4 temas)", ORANGE),
    ]
    xs = [150, 365, 580, 795, 1010]
    for x, yr, name, desc, col in zip(xs, [m[0] for m in milestones], [m[1] for m in milestones], [m[2] for m in milestones], [m[3] for m in milestones]):
        draw.ellipse([x - 24, y_line - 24, x + 24, y_line + 24], fill=col, outline=WHITE, width=4)
        _draw_centered_wrapped(draw, (x - 65, y_line - 95, x + 65, y_line - 35), yr, _pil_font(22, True), col, max_chars=12)
        draw.rounded_rectangle([x - 92, y_line + 42, x + 92, y_line + 158], radius=12, fill=WHITE, outline=col, width=3)
        _draw_centered_wrapped(draw, (x - 86, y_line + 48, x + 86, y_line + 88), name, _pil_font(18, True), col, max_chars=18)
        _draw_centered_wrapped(draw, (x - 86, y_line + 88, x + 86, y_line + 152), desc, _pil_font(14, False), SLATE, max_chars=24)

    # Banda inferior: Familia ISO 27000
    draw.rounded_rectangle([40, 445, W - 40, 595], radius=14, fill=WHITE, outline=NAVY, width=2)
    draw.text((62, 458), "Ecosistema Familia ISO/IEC 27000:", font=_pil_font(18, True), fill=NAVY)
    fam = [
        ("27000", "Vocabulario", SLATE),
        ("ISO 27001", "Requisitos\n(CERTIFICABLE)", ORANGE),
        ("27002", "Guía 93\nControles", BLUE),
        ("27003", "Guía\nImplementación", TEAL),
        ("27004", "Métricas\ny Medición", GREEN),
        ("27005", "Gestión de\nRiesgos", RED),
        ("27701", "Privacidad\n(PIMS)", PURPLE),
    ]
    fw = 148
    for idx, (code, lbl, col) in enumerate(fam):
        fx = 60 + idx * 155
        if code == "ISO 27001":
            draw.rounded_rectangle([fx, 495, fx + fw, 580], radius=10, fill=col, outline=NAVY, width=3)
        else:
            draw.rounded_rectangle([fx, 495, fx + fw, 580], radius=10, fill=col)
        _draw_centered_wrapped(draw, (fx + 4, 500, fx + fw - 4, 530), code, _pil_font(17, True), WHITE, max_chars=14)
        _draw_centered_wrapped(draw, (fx + 4, 532, fx + fw - 4, 576), lbl, _pil_font(13, False), WHITE, max_chars=16)
    return img


def _gen_triada_cid():
    img, draw, W, H = _new_canvas(
        "Tríada de la Seguridad de la Información (CID / CIA)",
        "Preservación de Confidencialidad, Integridad y Disponibilidad — ISO/IEC 27000"
    )
    # Triángulo central izquierdo
    cx, cy = 330, 365
    top = (cx, 155)
    left = (120, 520)
    right = (540, 520)
    draw.polygon([top, left, right], fill=(235, 244, 255), outline=NAVY, width=6)
    _draw_centered_wrapped(draw, (cx - 110, 325, cx + 110, 440), "SEGURIDAD DE\nLA INFORMACIÓN\n(SGSI)", _pil_font(22, True), NAVY, max_chars=18)

    # Nodos en vértices
    nodes = [
        (top[0], top[1] + 15, "CONFIDENCIALIDAD", BLUE),
        (left[0] + 40, left[1] - 10, "INTEGRIDAD", GREEN),
        (right[0] - 40, right[1] - 10, "DISPONIBILIDAD", ORANGE),
    ]
    for nx, ny, label, col in nodes:
        draw.rounded_rectangle([nx - 105, ny - 26, nx + 105, ny + 26], radius=24, fill=col, outline=WHITE, width=3)
        _draw_centered_wrapped(draw, (nx - 100, ny - 22, nx + 100, ny + 22), label, _pil_font(16, True), WHITE, max_chars=20)

    # Tarjetas explicativas a la derecha
    cards = [
        ("Confidencialidad (ISO 27000 - 2.13)",
         "No revelación ni acceso a personas, entidades o procesos no autorizados.\nControles: Cifrado, Control de acceso (RBAC), NDA, DLP.", BLUE),
        ("Integridad (ISO 27000 - 2.36)",
         "Salvaguardar la exactitud y completitud de la información y sus métodos.\nControles: Hashing, Firmas digitales, Control de cambios, Logs.", GREEN),
        ("Disponibilidad (ISO 27000 - 2.10)",
         "Accesible y utilizable cuando lo requiera una entidad autorizada.\nControles: Respaldos probados, Redundancia, Anti-DDoS, BCP.", ORANGE),
        ("Propiedades Extendidas",
         "Autenticidad • Trazabilidad (Accountability) • No Repudio • Confiabilidad", PURPLE),
    ]
    y = 118
    for title, desc, col in cards:
        h = 114 if "Extendidas" not in title else 80
        draw.rounded_rectangle([610, y, W - 36, y + h], radius=12, fill=WHITE, outline=col, width=3)
        draw.rectangle([610, y, 624, y + h], fill=col)
        draw.text((640, y + 10), title, font=_pil_font(18, True), fill=col)
        lines = []
        for p in desc.split('\n'):
            lines.extend(textwrap.wrap(p, width=68))
        ty = y + 38
        for ln in lines:
            draw.text((640, ty), ln, font=_pil_font(14, False), fill=SLATE)
            ty += 20
        y += h + 14
    return img


def _gen_ciclo_phva_sgsi():
    img, draw, W, H = _new_canvas(
        "Ciclo Deming PHVA (PDCA) Aplicado al SGSI",
        "Alineación de las Cláusulas 4 a 10 de ISO/IEC 27001:2022"
    )
    # 4 Cuadrantes alrededor de un círculo central
    cx, cy = 600, 355
    quads = [
        ((50, 125, 560, 330), "PLANEAR (Plan)", "Cláusulas 4, 5, 6 y 7",
         "• Cl. 4 Contexto y Alcance\n• Cl. 5 Liderazgo y Política\n• Cl. 6 Riesgos, SoA y Objetivos\n• Cl. 7 Recursos, Competencia y Docs", GREEN),
        ((640, 125, 1150, 330), "HACER (Do)", "Cláusula 8 — Operación",
         "• 8.1 Control operacional y cambios\n• Control de servicios externos\n• 8.2 Ejecutar evaluación de riesgos\n• 8.3 Ejecutar plan de tratamiento", ORANGE),
        ((640, 380, 1150, 585), "VERIFICAR (Check)", "Cláusula 9 — Evaluación",
         "• 9.1 Seguimiento, medición y KPIs\n• 9.2 Auditorías internas (1ª parte)\n• 9.3 Revisión por la Dirección\n• Evidencia documentada del desempeño", BLUE),
        ((50, 380, 560, 585), "ACTUAR (Act)", "Cláusula 10 — Mejora",
         "• 10.1 Mejora continua del SGSI\n• 10.2 No conformidades\n• Análisis de causa raíz\n• Acciones correctivas y eficacia", TEAL),
    ]
    for (x0, y0, x1, y1), title, sub, body, col in quads:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=16, fill=WHITE, outline=col, width=4)
        draw.rounded_rectangle([x0, y0, x1, y0 + 52], radius=14, fill=col)
        draw.text((x0 + 20, y0 + 12), f"{title}   |   {sub}", font=_pil_font(20, True), fill=WHITE)
        ty = y0 + 66
        for ln in body.split('\n'):
            draw.text((x0 + 22, ty), ln, font=_pil_font(16, False), fill=NAVY)
            ty += 31

    # Flechas de flujo entre cuadrantes
    # Plan -> Do
    draw.polygon([(568, 215), (626, 215), (626, 203), (638, 225), (626, 247), (626, 235), (568, 235)], fill=NAVY)
    # Do -> Check
    draw.polygon([(885, 336), (905, 336), (905, 364), (917, 364), (895, 376), (873, 364), (885, 364)], fill=NAVY)
    # Check -> Act
    draw.polygon([(632, 475), (574, 475), (574, 463), (562, 485), (574, 507), (574, 495), (632, 495)], fill=NAVY)
    # Act -> Plan
    draw.polygon([(295, 374), (315, 374), (315, 346), (327, 346), (305, 334), (283, 346), (295, 346)], fill=NAVY)

    # Centro SGSI
    draw.ellipse([cx - 66, cy - 66, cx + 66, cy + 66], fill=NAVY, outline=GOLD, width=5)
    _draw_centered_wrapped(draw, (cx - 56, cy - 40, cx + 56, cy + 40), "SGSI\nISO 27001\nMEJORA", _pil_font(18, True), WHITE, max_chars=12)
    return img


def _gen_matriz_foda_contexto():
    img, draw, W, H = _new_canvas(
        "Cláusula 4: Matriz FODA (4.1) → Partes Interesadas (4.2) → Alcance (4.3)",
        "Diagnóstico de Contexto Interno y Externo como insumo del Alcance del SGSI"
    )
    # Matriz FODA a la izquierda
    draw.text((40, 108), "ANÁLISIS FODA (Cláusula 4.1)", font=_pil_font(19, True), fill=NAVY)
    boxes = [
        ((40, 140, 385, 345), "FORTALEZAS (Interno +)", "• Apoyo de la Alta Dirección\n• Infraestructura cloud cifrada\n• Talento técnico especializado", GREEN),
        ((400, 140, 745, 345), "DEBILIDADES (Interno -)", "• Inventario de activos incompleto\n• Baja cultura contra phishing\n• Procesos manuales sin documentar", RED),
        ((40, 360, 385, 565), "OPORTUNIDADES (Externo +)", "• Certificación como ventaja comercial\n• Proveedores cloud certificados\n• Automatización de cumplimiento", BLUE),
        ((400, 360, 745, 565), "AMENAZAS (Externo -)", "• Ataques de ransomware y phishing\n• Multas por protección de datos\n• Brechas en cadena de suministro", ORANGE),
    ]
    for (x0, y0, x1, y1), title, body, col in boxes:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=WHITE, outline=col, width=3)
        draw.rounded_rectangle([x0, y0, x1, y0 + 44], radius=10, fill=col)
        draw.text((x0 + 14, y0 + 10), title, font=_pil_font(17, True), fill=WHITE)
        ty = y0 + 58
        for ln in body.split('\n'):
            draw.text((x0 + 16, ty), ln, font=_pil_font(15, False), fill=NAVY)
            ty += 34

    # Flecha hacia la derecha (Construcción del Alcance)
    draw.polygon([(762, 340), (805, 340), (805, 326), (828, 355), (805, 384), (805, 370), (762, 370)], fill=NAVY)

    # Panel derecho: Insumos de 4.3 Alcance
    draw.rounded_rectangle([840, 140, W - 36, 565], radius=14, fill=NAVY, outline=GOLD, width=3)
    _draw_centered_wrapped(draw, (852, 154, W - 48, 210), "4.3 ALCANCE DEL SGSI\n(Información Documentada)", _pil_font(19, True), GOLD, max_chars=26)
    items = [
        ("4.1 Contexto", "Cuestiones internas y externas", GREEN),
        ("4.2 Partes Interesadas", "Requisitos legales, regulatorios y contractuales", BLUE),
        ("Interfaces Externas", "Dependencias con nube y terceros", ORANGE),
        ("Límites y Exclusiones", "Físicos, organizacionales, TI y exclusiones justificadas", TEAL),
    ]
    iy = 225
    for t, d, col in items:
        draw.rounded_rectangle([860, iy, W - 56, iy + 74], radius=10, fill=WHITE)
        draw.rectangle([860, iy, 872, iy + 74], fill=col)
        draw.text((884, iy + 8), t, font=_pil_font(16, True), fill=col)
        _draw_centered_wrapped(draw, (880, iy + 32, W - 64, iy + 70), d, _pil_font(13, False), SLATE, max_chars=34)
        iy += 82
    return img


def _gen_gobierno_liderazgo():
    img, draw, W, H = _new_canvas(
        "Cláusula 5: Pirámide de Gobierno SGSI y Política de Seguridad (5.2)",
        "Liderazgo indelegable, Comité SGSI e independencia del Oficial de Seguridad"
    )
    # Pirámide a la izquierda (4 niveles)
    levels = [
        (335, 130, 310, "ALTA DIRECCIÓN (5.1)", "Alineación estratégica, recursos y política", NAVY),
        (335, 235, 405, "COMITÉ SGSI", "Alta Dirección, TI, Legal, RR.HH., Finanzas", BLUE),
        (335, 340, 500, "OFICIAL DE SEGURIDAD / CISO (5.3)", "Independiente de TI • Asegura conformidad e informa desempeño", TEAL),
        (335, 445, 595, "PROPIETARIOS DE ACTIVOS Y COLABORADORES", "Cumplimiento de políticas, reporte de eventos y operación segura", GREEN),
    ]
    for cx, y, w, t, d, col in levels:
        x0, x1 = cx - w // 2, cx + w // 2
        draw.rounded_rectangle([x0, y, x1, y + 88], radius=12, fill=col, outline=WHITE, width=3)
        _draw_centered_wrapped(draw, (x0 + 10, y + 8, x1 - 10, y + 42), t, _pil_font(16, True), WHITE, max_chars=42)
        _draw_centered_wrapped(draw, (x0 + 10, y + 44, x1 - 10, y + 82), d, _pil_font(13, False), GOLD if col == NAVY else WHITE, max_chars=44)

    # Panel derecho: 7 requisitos de Política 5.2
    draw.rounded_rectangle([670, 125, W - 36, 555], radius=14, fill=WHITE, outline=BLUE, width=3)
    draw.rounded_rectangle([670, 125, W - 36, 178], radius=12, fill=BLUE)
    draw.text((690, 140), "5.2 Política de Seguridad — 7 Requisitos (a–g)", font=_pil_font(19, True), fill=WHITE)

    reqs = [
        ("a)", "Adecuada al propósito de la organización"),
        ("b)", "Incluye objetivos de SI o marco para establecerlos (6.2)"),
        ("c)", "Compromiso de satisfacer requisitos aplicables"),
        ("d)", "Compromiso de mejora continua del SGSI"),
        ("e)", "Disponible como INFORMACIÓN DOCUMENTADA"),
        ("f)", "Comunicada dentro de toda la organización"),
        ("g)", "Disponible para partes interesadas pertinentes"),
    ]
    ry = 194
    for letter, txt in reqs:
        col = ORANGE if letter in ("e)", "f)", "g)") else NAVY
        draw.rounded_rectangle([690, ry, 732, ry + 36], radius=8, fill=col)
        _draw_centered_wrapped(draw, (690, ry, 732, ry + 36), letter, _pil_font(15, True), WHITE, max_chars=5)
        draw.text((746, ry + 7), txt, font=_pil_font(15, False), fill=NAVY)
        ry += 49
    return img


def _gen_proceso_iso31000_riesgos():
    img, draw, W, H = _new_canvas(
        "Cláusula 6 & ISO 31000: Proceso Integral de Gestión de Riesgos",
        "Evaluación (6.1.2), 4 Estrategias de Tratamiento (6.1.3), SoA y Riesgo Residual"
    )
    # Izquierda: Flujo ISO 31000
    draw.rounded_rectangle([40, 130, 120, 565], radius=10, fill=BLUE)
    _draw_centered_wrapped(draw, (42, 220, 118, 480), "COMUNI-\nCACIÓN\nY\nCONSULTA", _pil_font(14, True), WHITE, max_chars=10)

    draw.rounded_rectangle([540, 130, 620, 565], radius=10, fill=GREEN)
    _draw_centered_wrapped(draw, (542, 220, 618, 480), "SEGUI-\nMIENTO\nY\nREVISIÓN", _pil_font(14, True), WHITE, max_chars=10)

    steps = [
        (140, 132, 520, 210, "1. Alcance, Contexto y Criterios (6.1.2 a)", "Criterios de aceptación y evaluación consistente", NAVY),
        (140, 224, 520, 376, "2. Evaluación del Riesgo (6.1.2 c–e)", "Identificación (Activos, Amenazas, Vulnerabilidades,\nPropietarios) → Análisis (P × I) → Valoración", ORANGE),
        (140, 390, 520, 470, "3. Tratamiento del Riesgo (6.1.3)", "Selección de controles (Anexo A) + SoA + Plan", RED),
        (140, 484, 520, 565, "4. Registro e Informe (Docs Obligatorios)", "Aprobación del Plan y Aceptación del Riesgo Residual", PURPLE),
    ]
    for x0, y0, x1, y1, t, d, col in steps:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=WHITE, outline=col, width=3)
        draw.rectangle([x0, y0, x1, y0 + 34], fill=col)
        draw.text((x0 + 14, y0 + 6), t, font=_pil_font(15, True), fill=WHITE)
        _draw_centered_wrapped(draw, (x0 + 10, y0 + 38, x1 - 10, y1 - 6), d, _pil_font(13, False), NAVY, max_chars=52)

    # Derecha: 4 Estrategias de Tratamiento + Fórmula Riesgo Residual
    draw.text((660, 122), "4 OPCIONES DE TRATAMIENTO (6.1.3)", font=_pil_font(19, True), fill=NAVY)
    opts = [
        ((660, 156, 905, 290), "MITIGAR", "Implementar controles\n(Anexo A / ISO 27002)\npara reducir P o I", BLUE),
        ((920, 156, 1165, 290), "EVITAR", "Cancelar o eliminar la\nactividad o activo que\ngenera el riesgo", RED),
        ((660, 305, 905, 439), "TRANSFERIR", "Compartir impacto vía\nseguros u outsourcing\n(no la responsabilidad)", TEAL),
        ((920, 305, 1165, 439), "ASUMIR / RETENER", "Aceptación informada\ny firmada por el\nPropietario del Riesgo", SLATE),
    ]
    for (x0, y0, x1, y1), t, d, col in opts:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=col, outline=WHITE, width=2)
        _draw_centered_wrapped(draw, (x0 + 8, y0 + 10, x1 - 8, y0 + 44), t, _pil_font(18, True), WHITE, max_chars=20)
        _draw_centered_wrapped(draw, (x0 + 10, y0 + 48, x1 - 10, y1 - 10), d, _pil_font(14, False), WHITE, max_chars=24)

    # Barra inferior derecha: Riesgo Inherente -> Riesgo Residual
    draw.rounded_rectangle([660, 465, 1165, 565], radius=12, fill=WHITE, outline=NAVY, width=3)
    draw.rounded_rectangle([676, 485, 818, 545], radius=10, fill=RED)
    _draw_centered_wrapped(draw, (676, 485, 818, 545), "Riesgo\nInherente", _pil_font(15, True), WHITE, max_chars=12)
    draw.text((826, 498), "+", font=_pil_font(26, True), fill=NAVY)
    draw.rounded_rectangle([852, 485, 994, 545], radius=10, fill=BLUE)
    _draw_centered_wrapped(draw, (852, 485, 994, 545), "Controles\n(SoA)", _pil_font(15, True), WHITE, max_chars=12)
    draw.text((1002, 498), "=", font=_pil_font(26, True), fill=NAVY)
    draw.rounded_rectangle([1026, 485, 1152, 545], radius=10, fill=GREEN)
    _draw_centered_wrapped(draw, (1026, 485, 1152, 545), "Riesgo\nResidual", _pil_font(15, True), WHITE, max_chars=12)
    return img


def _gen_pilares_soporte_doc():
    img, draw, W, H = _new_canvas(
        "Cláusula 7: Los 5 Pilares de Soporte y Ciclo Documental (7.5)",
        "Habilitadores del SGSI: Personas, Cultura, Comunicación y Control de Información"
    )
    pilares = [
        ("7.1", "Recursos", "Presupuesto, personal,\ninfraestructura y tiempo", BLUE),
        ("7.2", "Competencia", "Educación, formación,\nexperiencia + evidencia", TEAL),
        ("7.3", "Concienciación", "Política, aporte propio e\nimplicaciones de fallar", GREEN),
        ("7.4", "Comunicación", "Qué, cuándo, con quién\ny cómo comunicar", ORANGE),
        ("7.5", "Info. Documentada", "Creación, versión, acceso,\nprotección y retención", PURPLE),
    ]
    pw = 208
    for i, (num, title, desc, col) in enumerate(pilares):
        x = 42 + i * 228
        draw.rounded_rectangle([x, 125, x + pw, 360], radius=14, fill=WHITE, outline=col, width=3)
        draw.rounded_rectangle([x, 125, x + pw, 195], radius=12, fill=col)
        _draw_centered_wrapped(draw, (x + 6, 130, x + pw - 6, 162), num, _pil_font(22, True), GOLD, max_chars=8)
        _draw_centered_wrapped(draw, (x + 6, 162, x + pw - 6, 192), title, _pil_font(17, True), WHITE, max_chars=18)
        _draw_centered_wrapped(draw, (x + 10, 210, x + pw - 10, 345), desc, _pil_font(15, False), NAVY, max_chars=22)

    # Ciclo de Vida Información Documentada (7.5)
    draw.rounded_rectangle([42, 400, W - 42, 585], radius=14, fill=NAVY, outline=GOLD, width=3)
    draw.text((66, 415), "Ciclo de Vida de la Información Documentada (Cláusula 7.5.2 y 7.5.3):", font=_pil_font(18, True), fill=GOLD)
    etapas = [
        ("1. Creación", "Título, fecha, autor\ny formato"),
        ("2. Revisión y\nAprobación", "Idoneidad y\nadecuación"),
        ("3. Distribución\ny Acceso", "Disponible donde\nse necesite"),
        ("4. Protección y\nVersionado", "Confidencialidad,\nintegridad, cambios"),
        ("5. Retención y\nDisposición", "Archivado legal y\nborrado seguro"),
    ]
    ew = 198
    for i, (et, ed) in enumerate(etapas):
        ex = 66 + i * 218
        draw.rounded_rectangle([ex, 456, ex + ew, 562], radius=10, fill=WHITE)
        _draw_centered_wrapped(draw, (ex + 6, 462, ex + ew - 6, 506), et, _pil_font(15, True), BLUE, max_chars=18)
        _draw_centered_wrapped(draw, (ex + 6, 508, ex + ew - 6, 556), ed, _pil_font(13, False), SLATE, max_chars=22)
        if i < len(etapas) - 1:
            draw.polygon([(ex + ew + 3, 502), (ex + ew + 16, 510), (ex + ew + 3, 518)], fill=GOLD)
    return img


def _gen_matriz_calor_riesgos():
    img, draw, W, H = _new_canvas(
        "Cláusula 8: Matriz de Calor de Riesgos 5×5 (Probabilidad × Impacto)",
        "Criterios de calificación operativa (8.2) y respuesta al riesgo (8.3)"
    )
    # Matriz 5x5 a la izquierda
    probs = ["5 Casi Seguro", "4 Probable", "3 Posible", "2 Improbable", "1 Raro"]
    imps = ["1 Insignif.", "2 Menor", "3 Dañino", "4 Severo", "5 Crítico"]
    start_x, start_y = 205, 165
    cell_w, cell_h = 108, 72

    draw.text((start_x + 190, 112), "IMPACTO / CONSECUENCIA", font=_pil_font(17, True), fill=NAVY)
    for c, ilbl in enumerate(imps):
        x0 = start_x + c * cell_w
        draw.rounded_rectangle([x0 + 2, 136, x0 + cell_w - 2, 162], radius=6, fill=NAVY)
        _draw_centered_wrapped(draw, (x0 + 2, 136, x0 + cell_w - 2, 162), ilbl, _pil_font(13, True), WHITE, max_chars=14)

    for r, plbl in enumerate(probs):
        y0 = start_y + r * cell_h
        draw.rounded_rectangle([42, y0 + 3, start_x - 8, y0 + cell_h - 3], radius=6, fill=NAVY)
        _draw_centered_wrapped(draw, (46, y0 + 3, start_x - 12, y0 + cell_h - 3), plbl, _pil_font(14, True), WHITE, max_chars=16)
        p_val = 5 - r
        for c in range(5):
            i_val = c + 1
            score = p_val * i_val
            if score <= 3:
                col, tag = (40, 167, 69), f"B ({score})"
            elif score <= 8:
                col, tag = (132, 204, 22), f"M ({score})"
            elif score <= 15:
                col, tag = (245, 158, 11), f"A ({score})"
            else:
                col, tag = RED, f"E ({score})"
            x0 = start_x + c * cell_w
            draw.rounded_rectangle([x0 + 3, y0 + 3, x0 + cell_w - 3, y0 + cell_h - 3], radius=8, fill=col, outline=WHITE, width=2)
            _draw_centered_wrapped(draw, (x0 + 4, y0 + 4, x0 + cell_w - 4, y0 + cell_h - 4), tag, _pil_font(18, True), WHITE if col != (132, 204, 22) else NAVY, max_chars=10)

    # Leyenda operativa a la derecha
    draw.text((785, 135), "Zonas y Respuesta Operativa:", font=_pil_font(19, True), fill=NAVY)
    zones = [
        ("B — Zona Baja (1–3)", "Asumir el riesgo bajo monitoreo rutinario.", (40, 167, 69)),
        ("M — Zona Moderada (4–8)", "Asumir con seguimiento o aplicar controles graduales.", (132, 204, 22)),
        ("A — Zona Alta (9–15)", "Plan de tratamiento prioritario: Mitigar, Evitar o Transferir.", (245, 158, 11)),
        ("E — Zona Extrema (16–25)", "Acción inmediata obligatoria + escalamiento a Alta Dirección.", RED),
    ]
    zy = 175
    for title, desc, col in zones:
        draw.rounded_rectangle([785, zy, W - 36, zy + 82], radius=10, fill=WHITE, outline=col, width=3)
        draw.rectangle([785, zy, 800, zy + 82], fill=col)
        draw.text((814, zy + 10), title, font=_pil_font(16, True), fill=col if col != (132, 204, 22) else GREEN)
        _draw_centered_wrapped(draw, (810, zy + 36, W - 46, zy + 78), desc, _pil_font(13, False), SLATE, max_chars=44)
        zy += 94
    return img


def _gen_evaluacion_auditorias():
    img, draw, W, H = _new_canvas(
        "Cláusula 9: Circuito de Evaluación y Tipos de Auditoría",
        "Medición (9.1), Auditoría Interna/Externa (9.2) y Revisión por la Dirección (9.3)"
    )
    # Parte superior: 3 tipos de auditoría
    draw.text((42, 108), "TIPOS DE AUDITORÍA (ISO 19011 / Cláusula 9.2)", font=_pil_font(19, True), fill=NAVY)
    audits = [
        ("1ª PARTE — AUDITORÍA INTERNA", "Realizada por o en nombre de\nla propia organización.\nVerifica conformidad e eficacia\n(Requisito 9.2 ISO 27001).", GREEN),
        ("2ª PARTE — PARTES INTERESADAS", "Realizada por clientes o socios\ncon interés en la organización\n(ej. auditoría a proveedores\ncloud o de outsourcing).", BLUE),
        ("3ª PARTE — CERTIFICACIÓN / LEGAL", "Realizada por organismo\nindependiente acreditado.\nEmite certificado ISO 27001\no verifica cumplimiento legal.", PURPLE),
    ]
    aw = 355
    for i, (t, d, col) in enumerate(audits):
        ax = 42 + i * 380
        draw.rounded_rectangle([ax, 142, ax + aw, 342], radius=14, fill=WHITE, outline=col, width=3)
        draw.rounded_rectangle([ax, 142, ax + aw, 192], radius=12, fill=col)
        _draw_centered_wrapped(draw, (ax + 8, 146, ax + aw - 8, 188), t, _pil_font(15, True), WHITE, max_chars=34)
        _draw_centered_wrapped(draw, (ax + 14, 200, ax + aw - 14, 334), d, _pil_font(15, False), NAVY, max_chars=34)

    # Parte inferior: Circuito 9.1 -> 9.2 -> 9.3
    draw.rounded_rectangle([42, 378, W - 42, 582], radius=14, fill=NAVY, outline=GOLD, width=3)
    draw.text((66, 392), "Circuito de Verificación del Desempeño (Evidencia Documentada Obligatoria):", font=_pil_font(18, True), fill=GOLD)
    blocks = [
        ("9.1 Medición y KPIs", "Qué, cómo, cuándo y quién.\nResultados COMPARABLES y\nREPRODUCIBLES.", TEAL),
        ("9.2 Auditoría Interna", "Uno o varios programas.\nObjetividad e imparcialidad.\nInformes a gerentes.", BLUE),
        ("9.3 Revisión por Dirección", "A intervalos planificados.\nEntradas (9.3.2) → Decisiones\nde mejora y cambios (9.3.3).", ORANGE),
    ]
    bw = 326
    for i, (bt, bd, col) in enumerate(blocks):
        bx = 66 + i * 370
        draw.rounded_rectangle([bx, 434, bx + bw, 562], radius=12, fill=WHITE)
        draw.rectangle([bx, 434, bx + bw, 472], fill=col)
        _draw_centered_wrapped(draw, (bx + 6, 436, bx + bw - 6, 470), bt, _pil_font(17, True), WHITE, max_chars=28)
        _draw_centered_wrapped(draw, (bx + 10, 478, bx + bw - 10, 556), bd, _pil_font(14, False), NAVY, max_chars=34)
        if i < 2:
            draw.polygon([(bx + bw + 8, 490), (bx + bw + 34, 502), (bx + bw + 8, 514)], fill=GOLD)
    return img


def _gen_flujo_accion_correctiva():
    img, draw, W, H = _new_canvas(
        "Cláusula 10: Gestión de No Conformidades (10.2) y Mejora Continua (10.1)",
        "Diferencia clave entre Corrección Inmediata y Acción Correctiva sobre la Causa Raíz"
    )
    steps = [
        ("1. DETECCIÓN", "Incumplimiento\nde un requisito\n(No Conformidad)", RED),
        ("2. CORRECCIÓN", "Contener y\ncorregir el fallo\ninmediato (10.2 a)", ORANGE),
        ("3. CAUSA RAÍZ", "5 Porqués /\nIshikawa +\nNC similares (b)", PURPLE),
        ("4. ACCIÓN\nCORRECTIVA", "Eliminar la causa\nraíz del proceso\n(10.2 c)", BLUE),
        ("5. EFICACIA", "Verificar que\nNO vuelva a\nocurrir (10.2 d–e)", GREEN),
    ]
    sw = 204
    for i, (t, d, col) in enumerate(steps):
        sx = 40 + i * 228
        draw.rounded_rectangle([sx, 145, sx + sw, 360], radius=14, fill=WHITE, outline=col, width=4)
        draw.rounded_rectangle([sx, 145, sx + sw, 220], radius=12, fill=col)
        _draw_centered_wrapped(draw, (sx + 6, 150, sx + sw - 6, 215), t, _pil_font(17, True), WHITE, max_chars=16)
        _draw_centered_wrapped(draw, (sx + 10, 232, sx + sw - 10, 348), d, _pil_font(15, False), NAVY, max_chars=20)
        if i < len(steps) - 1:
            draw.polygon([(sx + sw + 4, 244), (sx + sw + 20, 255), (sx + sw + 4, 266)], fill=NAVY)

    # Comparativa inferior Corrección vs Acción Correctiva + 10.1
    draw.rounded_rectangle([40, 405, 585, 575], radius=12, fill=(255, 247, 237), outline=ORANGE, width=3)
    draw.text((60, 418), "CORRECCIÓN (Ataca el síntoma)", font=_pil_font(18, True), fill=ORANGE)
    _draw_centered_wrapped(draw, (55, 450, 570, 565),
        "Resuelve el problema puntual hoy.\nEjemplo: Deshabilitar hoy la cuenta activa de un excolaborador.\n[!] NO garantiza que el error deje de repetirse.",
        _pil_font(15, False), NAVY, max_chars=56)

    draw.rounded_rectangle([615, 405, W - 40, 575], radius=12, fill=(236, 253, 245), outline=GREEN, width=3)
    draw.text((635, 418), "ACCIÓN CORRECTIVA → MEJORA CONTINUA (10.1)", font=_pil_font(18, True), fill=GREEN)
    _draw_centered_wrapped(draw, (630, 450, W - 55, 565),
        "Elimina la causa raíz permanentemente y fortalece el SGSI.\nEjemplo: Integrar flujo automático RR.HH.–TI para revocar bajas <24h.\n[OK] Se conserva evidencia de NC, acciones y resultados (10.2 f–g).",
        _pil_font(15, False), NAVY, max_chars=58)
    return img


def _gen_anexo_a_2022_distribucion():
    img, draw, W, H = _new_canvas(
        "Anexo A de ISO/IEC 27001:2022 — Distribución de los 93 Controles",
        "4 Grupos Temáticos (desde 114 controles / 14 dominios en 2013 → 93 controles / 4 temas en 2022)"
    )
    # Gráfica de barras horizontales a la izquierda
    bars = [
        ("A.5 Organizacionales", 37, 3, BLUE),
        ("A.8 Tecnológicos", 34, 7, RED),
        ("A.7 Físicos", 14, 1, ORANGE),
        ("A.6 Personas", 8, 0, GREEN),
    ]
    y = 145
    max_w = 365
    for label, count, nuevos, col in bars:
        draw.text((42, y), f"{label}", font=_pil_font(18, True), fill=NAVY)
        bw = int((count / 40.0) * max_w)
        draw.rounded_rectangle([42, y + 32, 42 + max_w, y + 74], radius=8, fill=(226, 232, 240))
        draw.rounded_rectangle([42, y + 32, 42 + bw, y + 74], radius=8, fill=col)
        lbl_nuevo = "1 nuevo" if nuevos == 1 else f"{nuevos} nuevos"
        draw.text((42 + max_w + 16, y + 40), f"{count} controles ({lbl_nuevo})", font=_pil_font(16, True), fill=col)
        y += 108

    # Panel derecho: Los 11 nuevos controles 2022
    draw.rounded_rectangle([680, 125, W - 36, 575], radius=14, fill=NAVY, outline=GOLD, width=3)
    draw.rounded_rectangle([702, 142, 712, 166], radius=3, fill=GOLD)
    draw.text((722, 140), "LOS 11 NUEVOS CONTROLES 2022", font=_pil_font(20, True), fill=GOLD)
    nuevos_list = [
        ("A.5.7", "Inteligencia de amenazas", BLUE),
        ("A.5.23", "Seguridad para servicios en la nube", BLUE),
        ("A.5.30", "Preparación TIC para continuidad negocio", BLUE),
        ("A.7.4", "Monitoreo de la seguridad física", ORANGE),
        ("A.8.9", "Gestión de la configuración", RED),
        ("A.8.10", "Eliminación de información", RED),
        ("A.8.11", "Enmascaramiento de datos", RED),
        ("A.8.12", "Prevención de fuga de datos (DLP)", RED),
        ("A.8.16", "Actividades de seguimiento (Monitoreo)", RED),
        ("A.8.23", "Filtrado web", RED),
        ("A.8.28", "Codificación segura", RED),
    ]
    ny = 182
    for code, name, col in nuevos_list:
        draw.rounded_rectangle([702, ny, 774, ny + 28], radius=6, fill=col)
        _draw_centered_wrapped(draw, (702, ny, 774, ny + 28), code, _pil_font(13, True), WHITE, max_chars=8)
        draw.text((786, ny + 4), name, font=_pil_font(15, False), fill=WHITE)
        ny += 35
    return img


GRAPHIC_GENERATORS = {
    "timeline_iso27001": _gen_timeline_iso27001,
    "triada_cid": _gen_triada_cid,
    "ciclo_phva_sgsi": _gen_ciclo_phva_sgsi,
    "matriz_foda_contexto": _gen_matriz_foda_contexto,
    "gobierno_liderazgo": _gen_gobierno_liderazgo,
    "proceso_iso31000_riesgos": _gen_proceso_iso31000_riesgos,
    "pilares_soporte_doc": _gen_pilares_soporte_doc,
    "matriz_calor_riesgos": _gen_matriz_calor_riesgos,
    "evaluacion_auditorias": _gen_evaluacion_auditorias,
    "flujo_accion_correctiva": _gen_flujo_accion_correctiva,
    "anexo_a_2022_distribucion": _gen_anexo_a_2022_distribucion,
}


def ensure_didactic_graphic(grafica_key, force=False):
    """Genera y almacena en caché la gráfica didáctica PNG y devuelve su ruta absoluta."""
    os.makedirs(SLIDES_IMG_DIR, exist_ok=True)
    out_path = os.path.join(SLIDES_IMG_DIR, f"{grafica_key}.png")
    if force or not os.path.exists(out_path):
        gen = GRAPHIC_GENERATORS.get(grafica_key)
        if not gen:
            return None
        img = gen()
        img.save(out_path, format="PNG", optimize=True)
    return out_path


def ensure_all_graphics(force=False):
    """Asegura que las 11 gráficas didácticas existan en disco."""
    paths = {}
    for k in GRAPHIC_GENERATORS:
        paths[k] = ensure_didactic_graphic(k, force=force)
    return paths


# ==============================================================================
# EXPORTADOR NATIVO A POWERPOINT (.PPTX) CON NOTAS DEL CAPACITADOR
# ==============================================================================

def _format_trainer_notes(slide_data, slide_num, total_slides):
    g = slide_data.get("guia_capacitador", {})
    return (
        f"GUÍA DEL CAPACITADOR — Diapositiva {slide_num}/{total_slides}\n"
        f"==================================================\n"
        f"TIEMPO SUGERIDO: {g.get('tiempo_min', '5 min')}\n\n"
        f"GUION DE EXPOSICIÓN:\n{g.get('guion', '')}\n\n"
        f"PREGUNTA DINAMIZADORA PARA EL GRUPO:\n{g.get('pregunta_dinamizadora', '')}\n\n"
        f"TIP CLAVE DE EXAMEN I27001F™:\n{g.get('tip_examen', '')}\n"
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


def build_module_pptx(modulo_id):
    """Genera un paquete .pptx completo (16:9) con gráficas didácticas y Guía del Capacitador en Notas."""
    deck = FOUNDATION_SLIDE_DECKS[modulo_id]
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    slides_list = deck["slides"]
    total_slides = len(slides_list) + 1  # +1 para la lámina final de Guía Rápida del Capacitador

    for idx, s in enumerate(slides_list, start=1):
        slide = prs.slides.add_slide(blank_layout)
        tipo = s["tipo"]

        if tipo == "portada":
            # Fondo corporativo Navy con panel lateral dorado
            _add_rect(slide, Inches(0), Inches(0), Inches(9.6), Inches(7.5), NAVY)
            _add_rect(slide, Inches(9.6), Inches(0), Inches(3.733), Inches(7.5), GOLD)
            _add_rect(slide, Inches(0.7), Inches(0.8), Inches(3.2), Inches(0.45), BLUE)

            tb_badge = slide.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(3.0), Inches(0.4))
            p = tb_badge.text_frame.paragraphs[0]
            p.text = f"PAQUETE {deck['paquete_num']}  •  I27001F™"
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = RGBColor(*WHITE)

            tb_title = slide.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(8.4), Inches(2.0))
            tf = tb_title.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = s["titulo"]
            p.font.size = Pt(36)
            p.font.bold = True
            p.font.color.rgb = RGBColor(*WHITE)

            p2 = tf.add_paragraph()
            p2.text = s["subtitulo"]
            p2.font.size = Pt(18)
            p2.font.color.rgb = RGBColor(*GOLD)
            p2.space_before = Pt(10)

            # Agenda en portada
            tb_ag = slide.shapes.add_textbox(Inches(0.7), Inches(3.9), Inches(8.4), Inches(2.8))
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
                pr.font.size = Pt(15)
                pr.font.color.rgb = RGBColor(*WHITE)
                pr.space_before = Pt(6)

            # Ficha derecha en panel dorado
            tb_side = slide.shapes.add_textbox(Inches(9.9), Inches(1.4), Inches(3.1), Inches(5.0))
            tf_s = tb_side.text_frame
            tf_s.word_wrap = True
            for label, val in [
                ("CERTIFICACIÓN", "ISO/IEC 27001:2022\nFoundation (I27001F™)"),
                ("SYLLABUS", "Versión V072026"),
                ("CLÁUSULA", deck["clausula"]),
                ("DURACIÓN ESTIMADA", deck["duracion_total"]),
                ("INCLUYE", "Gráfica didáctica,\nejemplo práctico y\nGuía del Capacitador"),
            ]:
                p_l = tf_s.add_paragraph()
                p_l.text = label
                p_l.font.size = Pt(11)
                p_l.font.bold = True
                p_l.font.color.rgb = RGBColor(*BLUE)
                p_l.space_before = Pt(14)
                p_v = tf_s.add_paragraph()
                p_v.text = val
                p_v.font.size = Pt(14)
                p_v.font.bold = True
                p_v.font.color.rgb = RGBColor(*NAVY)

        else:
            # Fondo claro + encabezado corporativo
            _add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), LIGHT_BG)
            _add_rect(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.15), NAVY)
            _add_rect(slide, Inches(0), Inches(1.15), Inches(13.333), Inches(0.08), GOLD)

            # Título y subtítulo en cabecera
            tb_h = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(10.6), Inches(0.95))
            tf_h = tb_h.text_frame
            tf_h.word_wrap = True
            p1 = tf_h.paragraphs[0]
            p1.text = s["titulo"]
            p1.font.size = Pt(24)
            p1.font.bold = True
            p1.font.color.rgb = RGBColor(*WHITE)
            p2 = tf_h.add_paragraph()
            p2.text = s["subtitulo"]
            p2.font.size = Pt(13)
            p2.font.color.rgb = RGBColor(*GOLD)

            # Etiqueta de tipo arriba derecha
            badge_map = {
                "contenido": ("CONCEPTOS", BLUE),
                "grafica": ("GRÁFICA DIDÁCTICA", TEAL),
                "ejemplo": ("EJEMPLO PRÁCTICO", GREEN),
                "taller": ("TALLER PRÁCTICO", ORANGE),
                "cierre": ("CLAVES EXAMEN", PURPLE),
            }
            b_lbl, b_col = badge_map.get(tipo, ("MÓDULO", BLUE))
            badge_shape = _add_rect(slide, Inches(11.15), Inches(0.32), Inches(1.85), Inches(0.45), b_col)
            bp = badge_shape.text_frame.paragraphs[0]
            bp.text = b_lbl
            bp.alignment = PP_ALIGN.CENTER
            bp.font.size = Pt(11)
            bp.font.bold = True
            bp.font.color.rgb = RGBColor(*WHITE)

            if tipo == "grafica" and s.get("grafica_key"):
                img_path = ensure_didactic_graphic(s["grafica_key"])
                if img_path and os.path.exists(img_path):
                    slide.shapes.add_picture(img_path, Inches(0.45), Inches(1.42), width=Inches(8.2))
                # Panel lateral derecho con puntos explicativos
                _add_rect(slide, Inches(8.85), Inches(1.42), Inches(4.05), Inches(5.4), WHITE, border_rgb=BORDER)
                tb_p = slide.shapes.add_textbox(Inches(9.0), Inches(1.55), Inches(3.75), Inches(5.15))
                tf_p = tb_p.text_frame
                tf_p.word_wrap = True
                ph = tf_p.paragraphs[0]
                ph.text = "Claves visuales:"
                ph.font.size = Pt(15)
                ph.font.bold = True
                ph.font.color.rgb = RGBColor(*BLUE)
                for pt_txt in s["puntos"]:
                    pr = tf_p.add_paragraph()
                    pr.text = f"• {pt_txt}"
                    pr.font.size = Pt(12.5)
                    pr.font.color.rgb = RGBColor(*NAVY)
                    pr.space_before = Pt(8)
            else:
                top_y = 1.45
                if tipo == "ejemplo" and s.get("ejemplo_escenario"):
                    _add_rect(slide, Inches(0.55), Inches(top_y), Inches(12.23), Inches(0.95), (236, 253, 245), border_rgb=GREEN)
                    tb_sc = slide.shapes.add_textbox(Inches(0.75), Inches(top_y + 0.1), Inches(11.85), Inches(0.8))
                    tf_sc = tb_sc.text_frame
                    tf_sc.word_wrap = True
                    psc = tf_sc.paragraphs[0]
                    psc.text = f"Escenario real: {s['ejemplo_escenario']}"
                    psc.font.size = Pt(14.5)
                    psc.font.bold = True
                    psc.font.color.rgb = RGBColor(*GREEN)
                    top_y += 1.12

                # Caja principal de puntos
                box_h = 6.82 - top_y
                _add_rect(slide, Inches(0.55), Inches(top_y), Inches(12.23), Inches(box_h), WHITE, border_rgb=BORDER)
                tb_body = slide.shapes.add_textbox(Inches(0.8), Inches(top_y + 0.18), Inches(11.75), Inches(box_h - 0.3))
                tf_b = tb_body.text_frame
                tf_b.word_wrap = True
                for i_pt, pt_txt in enumerate(s["puntos"]):
                    pr = tf_b.paragraphs[0] if i_pt == 0 else tf_b.add_paragraph()
                    pr.text = f"•  {pt_txt}"
                    pr.font.size = Pt(16 if len(s["puntos"]) <= 5 else 14.5)
                    pr.font.color.rgb = RGBColor(*NAVY)
                    pr.space_before = Pt(0 if i_pt == 0 else 11)

            # Pie de diapositiva
            tb_f = slide.shapes.add_textbox(Inches(0.5), Inches(7.02), Inches(12.33), Inches(0.35))
            pf = tb_f.text_frame.paragraphs[0]
            pf.text = f"ISO/IEC 27001:2022 Foundation (I27001F™)  |  Paquete {deck['paquete_num']}: {deck['titulo']}  |  Diapositiva {idx}/{total_slides}  |  (Ver Notas del Orador para Guía del Capacitador)"
            pf.font.size = Pt(10)
            pf.font.color.rgb = RGBColor(*SLATE)

        # Inyectar Guía del Capacitador en Notas del Orador nativas de PowerPoint
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = _format_trainer_notes(s, idx, total_slides)

    # Lámina final dedicada: Guía Rápida del Capacitador (Agenda y Tiempos del Paquete)
    s_guide = prs.slides.add_slide(blank_layout)
    _add_rect(s_guide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), LIGHT_BG)
    _add_rect(s_guide, Inches(0), Inches(0), Inches(13.333), Inches(1.15), NAVY)
    _add_rect(s_guide, Inches(0), Inches(1.15), Inches(13.333), Inches(0.08), GOLD)

    tb_gh = s_guide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12.3), Inches(0.95))
    tf_gh = tb_gh.text_frame
    p1 = tf_gh.paragraphs[0]
    p1.text = f"Guía del Capacitador — Resumen de Facilitación (Paquete {deck['paquete_num']})"
    p1.font.size = Pt(23)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(*WHITE)
    p2 = tf_gh.add_paragraph()
    p2.text = f"Duración total recomendada: {deck['duracion_total']}  |  Objetivo: {deck['objetivo_capacitacion']}"
    p2.font.size = Pt(12.5)
    p2.font.color.rgb = RGBColor(*GOLD)

    rows = len(slides_list) + 1
    table_shape = s_guide.shapes.add_table(rows, 4, Inches(0.45), Inches(1.42), Inches(12.43), Inches(5.35))
    table = table_shape.table
    table.columns[0].width = Inches(0.95)
    table.columns[1].width = Inches(3.2)
    table.columns[2].width = Inches(4.35)
    table.columns[3].width = Inches(3.93)

    headers = ["Tiempo", "Lámina", "Pregunta Dinamizadora", "Tip de Examen I27001F™"]
    for c_i, h_txt in enumerate(headers):
        cell = table.cell(0, c_i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(*BLUE)
        p = cell.text_frame.paragraphs[0]
        p.text = h_txt
        p.font.size = Pt(11.5)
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
            p.font.size = Pt(10)
            p.font.color.rgb = RGBColor(*NAVY)

    buf = io.BytesIO()
    prs.save(buf)
    buf.seek(0)
    return buf


# ==============================================================================
# EXPORTADOR A PDF (APAIASADO 16:9 + GUÍA DEL CAPACITADOR) CON FPDF2
# ==============================================================================

class _FoundationSlidePDF(FPDF):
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
    """Si usamos fuente TrueType Unicode devolvemos texto tal cual; si es fallback latin1 sanitizamos."""
    if pdf_obj.font_family_name == "UI":
        return txt
    repl = {"™": "(TM)", "▸": ">", "•": "-", "★": "*", "→": "->", "≥": ">=", "≤": "<=", "—": "-", "⚠": "!", "✔": "OK", "×": "x"}
    for k, v in repl.items():
        txt = txt.replace(k, v)
    return txt.encode("latin-1", "replace").decode("latin-1")


def build_module_pdf(modulo_id, incluir_guia=True):
    """Genera un PDF apaisado del paquete de diapositivas con gráficas didácticas y Guía del Capacitador."""
    deck = FOUNDATION_SLIDE_DECKS[modulo_id]
    pdf = _FoundationSlidePDF()
    ff = pdf.font_family_name
    slides_list = deck["slides"]
    total = len(slides_list)

    for idx, s in enumerate(slides_list, start=1):
        pdf.add_page()
        tipo = s["tipo"]
        g = s.get("guia_capacitador", {})

        # Área visual de la diapositiva: si incluye guía, ocupa y=0..142mm; guía ocupa y=145..202mm
        slide_h = 142 if incluir_guia else 198

        if tipo == "portada":
            pdf.set_fill_color(*NAVY)
            pdf.rect(0, 0, 215, slide_h, "F")
            pdf.set_fill_color(*GOLD)
            pdf.rect(215, 0, 82, slide_h, "F")

            pdf.set_fill_color(*BLUE)
            pdf.rect(14, 12, 72, 9, "F")
            pdf.set_xy(14, 13.5)
            pdf.set_font(ff, "B", 10)
            pdf.set_text_color(*WHITE)
            pdf.cell(72, 6, _safe_txt(pdf, f"PAQUETE {deck['paquete_num']}  •  I27001F™"), align="C")

            pdf.set_xy(14, 28)
            pdf.set_font(ff, "B", 22)
            pdf.set_text_color(*WHITE)
            pdf.multi_cell(192, 10, _safe_txt(pdf, s["titulo"]))

            pdf.set_x(14)
            pdf.set_font(ff, "", 12)
            pdf.set_text_color(*GOLD)
            pdf.multi_cell(192, 7, _safe_txt(pdf, s["subtitulo"]))

            pdf.ln(4)
            pdf.set_font(ff, "", 10.5)
            pdf.set_text_color(*WHITE)
            for pt_txt in s["puntos"]:
                pdf.set_x(16)
                pdf.multi_cell(188, 6.2, _safe_txt(pdf, f"•  {pt_txt}"))

            # Panel derecho dorado
            pdf.set_xy(222, 18)
            for lbl, val in [
                ("CERTIFICACIÓN", "ISO/IEC 27001:2022 Foundation"),
                ("SYLLABUS", "CertiProf V072026"),
                ("CLÁUSULA", deck["clausula"]),
                ("DURACIÓN", deck["duracion_total"]),
                ("CONTENIDO", "Gráfica + Ejemplo + Guía"),
            ]:
                pdf.set_x(222)
                pdf.set_font(ff, "B", 8.5)
                pdf.set_text_color(*BLUE)
                pdf.cell(68, 5, _safe_txt(pdf, lbl), ln=1)
                pdf.set_x(222)
                pdf.set_font(ff, "B", 10)
                pdf.set_text_color(*NAVY)
                pdf.multi_cell(68, 5.5, _safe_txt(pdf, val))
                pdf.ln(2.5)
        else:
            # Fondo claro + cabecera
            pdf.set_fill_color(*LIGHT_BG)
            pdf.rect(0, 0, 297, slide_h, "F")
            pdf.set_fill_color(*NAVY)
            pdf.rect(0, 0, 297, 25, "F")
            pdf.set_fill_color(*GOLD)
            pdf.rect(0, 25, 297, 1.8, "F")

            pdf.set_xy(10, 4)
            pdf.set_font(ff, "B", 15.5)
            pdf.set_text_color(*WHITE)
            pdf.cell(232, 8.5, _safe_txt(pdf, s["titulo"]), ln=1)
            pdf.set_x(10)
            pdf.set_font(ff, "", 9.5)
            pdf.set_text_color(*GOLD)
            pdf.cell(232, 6, _safe_txt(pdf, s["subtitulo"]))

            # Badge de tipo
            badge_map = {
                "contenido": ("CONCEPTOS", BLUE),
                "grafica": ("GRÁFICA", TEAL),
                "ejemplo": ("EJEMPLO", GREEN),
                "taller": ("TALLER", ORANGE),
                "cierre": ("CLAVES EXAMEN", PURPLE),
            }
            b_lbl, b_col = badge_map.get(tipo, ("MÓDULO", BLUE))
            pdf.set_fill_color(*b_col)
            pdf.rect(248, 7, 40, 10, "F")
            pdf.set_xy(248, 8.5)
            pdf.set_font(ff, "B", 9)
            pdf.set_text_color(*WHITE)
            pdf.cell(40, 7, _safe_txt(pdf, b_lbl), align="C")

            if tipo == "grafica" and s.get("grafica_key"):
                img_path = ensure_didactic_graphic(s["grafica_key"])
                img_w = 186 if incluir_guia else 205
                if img_path and os.path.exists(img_path):
                    pdf.image(img_path, x=10, y=31, w=img_w)
                # Puntos explicativos a la derecha
                rx = 10 + img_w + 5
                rw = 287 - rx
                pdf.set_fill_color(*WHITE)
                pdf.set_draw_color(*BORDER)
                pdf.rect(rx, 31, rw, slide_h - 36, "DF")
                pdf.set_xy(rx + 4, 34)
                pdf.set_font(ff, "B", 10)
                pdf.set_text_color(*BLUE)
                pdf.cell(rw - 8, 6, _safe_txt(pdf, "Claves visuales:"), ln=1)
                pdf.set_font(ff, "", 8.8)
                pdf.set_text_color(*NAVY)
                for pt_txt in s["puntos"]:
                    pdf.set_x(rx + 4)
                    pdf.multi_cell(rw - 8, 4.8, _safe_txt(pdf, f"• {pt_txt}"))
                    pdf.ln(1.2)
            else:
                cur_y = 31
                if tipo == "ejemplo" and s.get("ejemplo_escenario"):
                    pdf.set_fill_color(236, 253, 245)
                    pdf.set_draw_color(*GREEN)
                    pdf.rect(10, cur_y, 277, 17, "DF")
                    pdf.set_xy(14, cur_y + 2.5)
                    pdf.set_font(ff, "B", 9.8)
                    pdf.set_text_color(*GREEN)
                    pdf.multi_cell(269, 5.5, _safe_txt(pdf, f"Escenario real: {s['ejemplo_escenario']}"))
                    cur_y += 20

                pdf.set_fill_color(*WHITE)
                pdf.set_draw_color(*BORDER)
                pdf.rect(10, cur_y, 277, slide_h - cur_y - 5, "DF")
                pdf.set_xy(15, cur_y + 4)
                pdf.set_font(ff, "", 10.2 if len(s["puntos"]) <= 5 else 9.3)
                pdf.set_text_color(*NAVY)
                for pt_txt in s["puntos"]:
                    pdf.set_x(15)
                    pdf.multi_cell(267, 5.8 if incluir_guia else 7.2, _safe_txt(pdf, f"•  {pt_txt}"))
                    pdf.ln(1.8)

        # Panel inferior: GUÍA DEL CAPACITADOR
        if incluir_guia:
            gy = 145
            pdf.set_fill_color(255, 251, 235)  # Cream/amber tint
            pdf.set_draw_color(*GOLD_DARK)
            pdf.rect(10, gy, 277, 56, "DF")

            pdf.set_fill_color(*NAVY)
            pdf.rect(10, gy, 277, 7.5, "F")
            pdf.set_xy(13, gy + 1)
            pdf.set_font(ff, "B", 9)
            pdf.set_text_color(*GOLD)
            pdf.cell(
                200, 5.5,
                _safe_txt(pdf, f"GUÍA DEL CAPACITADOR — Diapositiva {idx}/{total}  |  Tiempo sugerido: {g.get('tiempo_min', '5 min')}")
            )
            pdf.set_xy(215, gy + 1)
            pdf.set_text_color(*WHITE)
            pdf.cell(69, 5.5, _safe_txt(pdf, f"Paquete {deck['paquete_num']} · I27001F™"), align="R")

            # Columna izquierda: Guion de exposición
            pdf.set_xy(13, gy + 9.5)
            pdf.set_font(ff, "B", 8.5)
            pdf.set_text_color(*NAVY)
            pdf.cell(152, 4.5, _safe_txt(pdf, "Guion de exposición:"), ln=1)
            pdf.set_x(13)
            pdf.set_font(ff, "", 8.3)
            pdf.set_text_color(*SLATE)
            pdf.multi_cell(152, 4.3, _safe_txt(pdf, g.get("guion", "")))

            # Separador vertical
            pdf.set_draw_color(*GOLD)
            pdf.line(169, gy + 9, 169, gy + 54)

            # Columna derecha: Pregunta dinamizadora + Tip de examen
            pdf.set_xy(173, gy + 9.5)
            pdf.set_font(ff, "B", 8.5)
            pdf.set_text_color(*BLUE)
            pdf.cell(111, 4.5, _safe_txt(pdf, "Pregunta dinamizadora:"), ln=1)
            pdf.set_x(173)
            pdf.set_font(ff, "", 8.2)
            pdf.set_text_color(*NAVY)
            pdf.multi_cell(111, 4.1, _safe_txt(pdf, g.get("pregunta_dinamizadora", "")))

            pdf.set_xy(173, gy + 32)
            pdf.set_font(ff, "B", 8.5)
            pdf.set_text_color(*ORANGE)
            pdf.cell(111, 4.5, _safe_txt(pdf, "Tip de examen I27001F™:"), ln=1)
            pdf.set_x(173)
            pdf.set_font(ff, "", 8.2)
            pdf.set_text_color(*NAVY)
            pdf.multi_cell(111, 4.1, _safe_txt(pdf, g.get("tip_examen", "")))

        # Pie de página
        pdf.set_xy(10, 203)
        pdf.set_font(ff, "", 7.5)
        pdf.set_text_color(*SLATE)
        pdf.cell(
            277, 4,
            _safe_txt(pdf, f"ISO/IEC 27001:2022 Foundation (I27001F™) — {deck['titulo']} — Página {idx} de {total}"),
            align="C"
        )

    raw_bytes = bytes(pdf.output())
    return io.BytesIO(raw_bytes)


def build_all_packages_zip(formato="pptx", incluir_guia=True):
    """Empaqueta los 11 módulos en un archivo ZIP en formato PPTX o PDF."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for mod_id, deck in FOUNDATION_SLIDE_DECKS.items():
            if formato == "pptx":
                data = build_module_pptx(mod_id).getvalue()
                fname = f"{deck['archivo_base']}.pptx"
            else:
                data = build_module_pdf(mod_id, incluir_guia=incluir_guia).getvalue()
                sufijo = "_con_Guia_Capacitador" if incluir_guia else "_Solo_Diapositivas"
                fname = f"{deck['archivo_base']}{sufijo}.pdf"
            zf.writestr(fname, data)
    buf.seek(0)
    return buf
