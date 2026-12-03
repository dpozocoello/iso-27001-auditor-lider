"""
Contenido estructurado para el apartado ISO/IEC 27001:2022 Foundation (I27001F™).
Basado fielmente en el Syllabus V072026 de CertiProf y en el material oficial EICA
(Material para Trainer, Conceptos Clave, Objetivos de Control y Complemento N°1 Glosario).
"""

FOUNDATION_META = {
    "codigo": "I27001F™",
    "nombre": "ISO/IEC 27001:2022 Foundation",
    "syllabus_version": "V072026",
    "organismo": "CertiProf®",
    "tipo_curso": "Profesional",
    "vigencia": "3 años",
    "requisitos_previos": "No hay requisitos previos formales para esta certificación.",
    "elegibilidad": "Cualquier persona interesada en ampliar sus conocimientos sobre la norma ISO/IEC 27001:2022 y los Sistemas de Gestión de Seguridad de la Información (SGSI).",
    "introduccion": (
        "La certificación ISO 27001:2022 Foundation (I27001F™) describe los requisitos para establecer, "
        "implementar, mantener y mejorar continuamente un Sistema de Gestión de Seguridad de la Información "
        "(SGSI), ciberseguridad y protección de la privacidad en el contexto de cualquier organización, "
        "sin importar su tipo, tamaño o naturaleza."
    ),
    "objetivos": [
        "Comprender y analizar los fundamentos de la norma ISO/IEC 27001:2022.",
        "Familiarizarse con los principios, conceptos y requisitos de la norma ISO/IEC 27001:2022.",
        "Entender cómo desarrollar, implementar y mantener un Sistema de Gestión de Seguridad de la Información (SGSI).",
        "Revisar y comprender el Anexo A de la norma ISO/IEC 27001:2022 (93 controles en 4 dominios temáticos).",
    ],
    "examen": {
        "preguntas": 40,
        "duracion_minutos": 60,
        "porcentaje_aprobacion": 70,
        "formato": "Opción múltiple (4 opciones)",
    },
}


FOUNDATION_MODULOS = [
    {
        "id": "modulo_1",
        "numero": "01",
        "titulo": "Introducción y Antecedentes",
        "subtitulo": "Historia de la norma, estructura ISO/IEC 27001:2022 y Familia ISO 27000",
        "icono": "fa-landmark",
        "color": "primary",
        "clausula": "Antecedentes y Cláusulas 0–2",
        "subtemas": [
            "Introducción a ISO/IEC 27001:2022",
            "Historia de la Norma (BS 7799-2 a ISO/IEC 27001:2022)",
            "ISO/IEC 27001:2022 - Estructura de Alto Nivel (Anexo SL)",
            "ISO 27000 - Familia de Normas SGSI",
        ],
        "lectura_relacionada": [
            {"titulo": "Norma ISO/IEC 27001:2022 (Texto completo)", "norma": "NTP-ISO-IEC-27001-2022"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "ISO/IEC 27001 es la ÚNICA norma certificable de la familia ISO 27000 porque contiene requisitos obligatorios ('debe').",
            "En 2022 la norma actualizó su título a: 'Seguridad de la información, ciberseguridad y protección de la privacidad — Sistemas de gestión de la seguridad de la información — Requisitos'.",
            "ISO/IEC 27001:2022 posee cláusulas obligatorias del 4 al 10 y un Anexo A normativo con 93 controles agrupados en 4 temas.",
            "Su origen histórico proviene del estándar británico BS 7799-2 (1998), publicado por BSI.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-info-circle me-2"></i>1.1 Introducción a ISO/IEC 27001:2022</h4>
            <p>La norma <strong>ISO/IEC 27001:2022</strong> es el estándar internacional más reconocido y adoptado para la gestión de la seguridad de la información, la ciberseguridad y la protección de la privacidad. Ha sido diseñada para:</p>
            <ul>
                <li>Proporcionar los <strong>requisitos</strong> para establecer, implementar, mantener y mejorar continuamente un <strong>SGSI</strong>.</li>
                <li>Permitir que partes internas y externas evalúen la capacidad de una organización para cumplir con sus propios requisitos de seguridad de la información.</li>
                <li>Incluir requisitos para la <strong>valoración y el tratamiento de riesgos</strong> adaptados a las necesidades de la organización.</li>
                <li>Aplicarse de forma genérica a <strong>cualquier tipo de organización</strong> (pública o privada, grande o pequeña, con o sin ánimo de lucro).</li>
                <li>Generar competitividad y capacidad de cumplimiento legal, regulatorio y contractual.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-history me-2"></i>1.2 Historia y Evolución de la Norma</h4>
            <div class="table-responsive">
                <table class="table table-bordered table-sm align-middle">
                    <thead class="table-light">
                        <tr><th>Año</th><th>Hito / Norma</th><th>Descripción</th></tr>
                    </thead>
                    <tbody>
                        <tr><td><strong>1995 / 1998</strong></td><td>BS 7799 (Partes 1 y 2)</td><td>Publicado por BSI (Reino Unido). Parte 1: buenas prácticas (no certificable); Parte 2 (1998): especificación de SGSI certificable.</td></tr>
                        <tr><td><strong>1999</strong></td><td>BS 7799-2:1999</td><td>Revisión conjunta de las partes 1 y 2.</td></tr>
                        <tr><td><strong>2002</strong></td><td>BS 7799-2:2002</td><td>Revisión y acercamiento a ISO 9001 e ISO 14001 adoptando el enfoque por procesos (PHVA).</td></tr>
                        <tr><td><strong>2005</strong></td><td>ISO/IEC 27001:2005</td><td>Primera edición como estándar internacional ISO/IEC (133 controles en 11 dominios).</td></tr>
                        <tr><td><strong>2013</strong></td><td>ISO/IEC 27001:2013</td><td>Segunda edición alineada al <strong>Anexo SL</strong> (estructura de alto nivel); 114 controles en 14 dominios.</td></tr>
                        <tr><td><strong>2022</strong></td><td><strong>ISO/IEC 27001:2022</strong></td><td>Tercera edición vigente. Incorpora explícitamente <em>ciberseguridad y protección de la privacidad</em>, cláusula 6.3 y reestructura el Anexo A en <strong>93 controles en 4 categorías</strong> (11 nuevos controles).</td></tr>
                    </tbody>
                </table>
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-sitemap me-2"></i>1.3 Estructura de ISO/IEC 27001:2022 (Anexo SL)</h4>
            <p>Al adoptar el <strong>Anexo SL</strong> de las Directivas ISO/IEC, comparte estructura de alto nivel, texto idéntico y términos comunes con ISO 9001, ISO 14001 e ISO 22301, facilitando sistemas integrados de gestión:</p>
            <div class="row g-2 mb-3">
                <div class="col-md-6">
                    <div class="p-3 bg-light rounded border h-100">
                        <strong class="text-secondary">Cláusulas Introductorias (Informativas)</strong>
                        <ul class="mb-0 mt-2 small">
                            <li><strong>0.</strong> Introducción</li>
                            <li><strong>1.</strong> Alcance</li>
                            <li><strong>2.</strong> Referencias normativas (ISO/IEC 27000)</li>
                            <li><strong>3.</strong> Términos y definiciones</li>
                        </ul>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="p-3 bg-light rounded border border-primary h-100">
                        <strong class="text-primary">Cláusulas de Requisitos (Auditables / Certificables)</strong>
                        <ul class="mb-0 mt-2 small">
                            <li><strong>4.</strong> Contexto de la organización &nbsp;|&nbsp; <strong>5.</strong> Liderazgo</li>
                            <li><strong>6.</strong> Planificación &nbsp;|&nbsp; <strong>7.</strong> Soporte (Apoyo)</li>
                            <li><strong>8.</strong> Operación &nbsp;|&nbsp; <strong>9.</strong> Evaluación del desempeño</li>
                            <li><strong>10.</strong> Mejora &nbsp;|&nbsp; <strong>Anexo A:</strong> 93 controles de referencia</li>
                        </ul>
                    </div>
                </div>
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-layer-group me-2"></i>1.4 Familia de Normas ISO/IEC 27000</h4>
            <p>La familia de normas SGSI proporciona estándares para requisitos, evaluación de la conformidad, orientación general y directrices sectoriales:</p>
            <ul>
                <li><strong>ISO/IEC 27000:</strong> Visión general, términos y vocabulario oficial.</li>
                <li><strong>ISO/IEC 27001:</strong> Requisitos del SGSI (<em>única certificable</em>).</li>
                <li><strong>ISO/IEC 27002:</strong> Guía / código de buenas prácticas para la implementación de los 93 controles de seguridad (no certificable).</li>
                <li><strong>ISO/IEC 27003:</strong> Guía de implementación de un SGSI.</li>
                <li><strong>ISO/IEC 27004:</strong> Seguimiento, medición, análisis y evaluación (métricas del SGSI).</li>
                <li><strong>ISO/IEC 27005:</strong> Directrices para la gestión de riesgos de seguridad de la información.</li>
                <li><strong>ISO/IEC 27006:</strong> Requisitos para los organismos que realizan auditoría y certificación de SGSI.</li>
                <li><strong>ISO/IEC 27007:</strong> Directrices para auditar sistemas de gestión de seguridad de la información.</li>
                <li><strong>ISO/IEC 27701:</strong> Extensión para la gestión de la información de privacidad (PIMS).</li>
            </ul>
        """,
    },
    {
        "id": "modulo_2",
        "numero": "02",
        "titulo": "Conceptos Clave del SGSI",
        "subtitulo": "Tríada CID, principios generales, factores críticos de éxito y beneficios",
        "icono": "fa-key",
        "color": "info",
        "clausula": "Fundamentos ISO/IEC 27000",
        "subtemas": [
            "Información y Principios Generales",
            "Seguridad de la Información (Tríada CID)",
            "El Sistema de Gestión",
            "Factores Críticos del Éxito de un SGSI",
            "Beneficios de la Familia de Normas SGSI",
        ],
        "lectura_relacionada": [],
        "taller_id": None,
        "puntos_clave_examen": [
            "Un SGSI es un enfoque sistemático basado en el riesgo de negocio que protege los activos de información mediante políticas, procesos, procedimientos, estructura organizativa, software y hardware.",
            "Las tres dimensiones fundamentales de la Seguridad de la Información son: Confidencialidad (2.13), Integridad (2.36) y Disponibilidad (2.10) según ISO 27000.",
            "El apoyo visible de la Alta Dirección, la alineación con los objetivos del negocio y un programa efectivo de concienciación son Factores Críticos de Éxito (FCE).",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-book-open me-2"></i>2.1 Información y Principios Generales</h4>
            <p>Un <strong>SGSI (Sistema de Gestión de la Seguridad de la Información)</strong> consiste en un conjunto de políticas, procedimientos, guías, recursos y actividades asociadas gestionadas de manera colectiva por una organización para establecer, implementar, operar, monitorear, revisar, mantener y mejorar la seguridad de la información en alineación con los objetivos de negocio.</p>
            <p><strong>Contribución clave de un SGSI a la organización:</strong></p>
            <div class="row">
                <div class="col-md-6">
                    <ul>
                        <li>Conciencia organizacional sobre la necesidad de seguridad de la información.</li>
                        <li>Asignación clara de responsabilidades y compromiso de la Alta Dirección.</li>
                        <li>Consideración de requisitos de partes interesadas.</li>
                        <li>Gestión de riesgos para seleccionar controles adecuados y lograr niveles aceptables.</li>
                    </ul>
                </div>
                <div class="col-md-6">
                    <ul>
                        <li>Integración de la seguridad como componente esencial de los procesos de negocio.</li>
                        <li>Prevención y detección activa de incidentes de seguridad.</li>
                        <li>Generación de capacidad de cumplimiento legal/contractual.</li>
                        <li>Mejora continua de los procesos.</li>
                    </ul>
                </div>
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-shield-alt me-2"></i>2.2 Seguridad de la Información (Tríada CID / CIA)</h4>
            <p>La seguridad de la información es la <em>preservación de la confidencialidad, la integridad y la disponibilidad de la información</em> (además de propiedades complementarias como autenticidad, trazabilidad, no repudio y confiabilidad):</p>
            <div class="row g-3 my-2">
                <div class="col-md-4">
                    <div class="card border-primary h-100">
                        <div class="card-body">
                            <h6 class="text-primary fw-bold"><i class="fas fa-lock me-1"></i> Confidencialidad</h6>
                            <p class="small mb-0">Propiedad de que la información <strong>no esté disponible ni sea revelada</strong> a individuos, entidades o procesos no autorizados (ISO 27000).</p>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card border-success h-100">
                        <div class="card-body">
                            <h6 class="text-success fw-bold"><i class="fas fa-check-double me-1"></i> Integridad</h6>
                            <p class="small mb-0">Propiedad de salvaguardar la <strong>exactitud y completitud</strong> de la información y los activos asociados (ISO 27000).</p>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card border-warning h-100">
                        <div class="card-body">
                            <h6 class="text-warning fw-bold"><i class="fas fa-server me-1"></i> Disponibilidad</h6>
                            <p class="small mb-0">Propiedad de que la información sea <strong>accesible y utilizable</strong> cuando lo requiera una entidad autorizada (ISO 27000).</p>
                        </div>
                    </div>
                </div>
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-cogs me-2"></i>2.3 El Sistema de Gestión</h4>
            <p>Un sistema de gestión utiliza un marco de recursos (estructura organizativa, políticas, planificación, responsabilidades, prácticas, procedimientos, procesos y recursos) que permite a la organización:</p>
            <ol>
                <li>Satisfacer los requisitos de seguridad de los clientes y otras partes interesadas.</li>
                <li>Mejorar los planes y actividades de la organización.</li>
                <li>Cumplir con los objetivos de seguridad de la información.</li>
                <li>Cumplir con regulaciones, leyes y obligaciones sectoriales.</li>
                <li>Gestionar los activos de información organizadamente facilitando la mejora continua y la adaptación al entorno.</li>
            </ol>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-star me-2"></i>2.4 Factores Críticos del Éxito de un SGSI</h4>
            <ul>
                <li>Alineación de la política, objetivos y actividades de seguridad con los objetivos del negocio.</li>
                <li>Enfoque y marco de diseño, ejecución, seguimiento y mejora acorde a la <strong>cultura organizacional</strong>.</li>
                <li>Apoyo visible y compromiso de todos los niveles de la dirección, especialmente la <strong>Alta Dirección</strong>.</li>
                <li>Comprensión de requisitos de protección mediante <strong>gestión del riesgo</strong> (ISO/IEC 27005).</li>
                <li>Programa efectivo de <strong>concienciación, formación y educación</strong> para empleados y partes interesadas.</li>
                <li>Proceso eficaz de <strong>gestión de incidentes</strong> y enfoque efectivo de <strong>continuidad del negocio</strong>.</li>
                <li>Sistema de medición para evaluar el desempeño y generar sugerencias de mejora.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-award me-2"></i>2.5 Beneficios de la Familia de Normas SGSI</h4>
            <ul>
                <li>Reducción estructurada de los riesgos asociados a la seguridad de la información.</li>
                <li>Gobierno del riesgo corporativo y lenguaje común internacional en seguridad de la información.</li>
                <li>Promoción de buenas prácticas aceptadas mundialmente y ventaja competitiva mediante certificación acreditada.</li>
                <li>Aumento de la confianza de clientes, reguladores y socios de negocio.</li>
                <li>Gestión eficaz de las inversiones en ciberseguridad y privacidad.</li>
            </ul>
        """,
    },
    {
        "id": "modulo_3",
        "numero": "03",
        "titulo": "Términos, Definiciones y Ciclo PHVA",
        "subtitulo": "Suplemento N°1 Glosario 27001, Estructura normativa y Ciclo Deming PHVA",
        "icono": "fa-sync-alt",
        "color": "secondary",
        "clausula": "Cláusula 3 y Enfoque PHVA",
        "subtemas": [
            "Términos y Definiciones (Suplemento N°1 Glosario 27001)",
            "Estructura detallada de la ISO/IEC 27001",
            "Ciclo Deming PHVA (Planear-Hacer-Verificar-Actuar) y SGSI",
        ],
        "lectura_relacionada": [],
        "taller_id": "taller_5_glosario",
        "puntos_clave_examen": [
            "ISO/IEC 27001:2022 ya no exige obligatoriamente nombrar el ciclo PHVA, pero sus cláusulas 4–10 siguen alineadas directamente con Planear (4–7), Hacer (8), Verificar (9) y Actuar (10).",
            "Distinguir con precisión: Corrección (elimina la no conformidad detectada) vs. Acción Correctiva (elimina la causa raíz para evitar recurrencia).",
            "Distinguir: Evento de seguridad (posible violación o situación desconocida) vs. Incidente de seguridad (evento único o serie con probabilidad significativa de comprometer operaciones del negocio).",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-spell-check me-2"></i>3.1 Términos y Definiciones Esenciales (Suplemento N°1)</h4>
            <p>ISO/IEC 27001 remite directamente a <strong>ISO/IEC 27000</strong> como fuente normativa de vocabulario. En la pestaña <strong>Glosario (90 Términos)</strong> de esta plataforma tienes el Suplemento N°1 completo con buscador y flashcards de práctica. Términos imprescindibles para el examen:</p>
            <ul>
                <li><strong>Activo:</strong> Cualquier información o elemento relacionado con su tratamiento (sistemas, soportes, edificios, personas) con valor para la organización.</li>
                <li><strong>Amenaza:</strong> Causa potencial de un incidente no deseado que puede provocar daños a un sistema o a la organización.</li>
                <li><strong>Vulnerabilidad:</strong> Debilidad de un activo o control que puede ser explotada por una o más amenazas.</li>
                <li><strong>Riesgo:</strong> Efecto de la incertidumbre sobre los objetivos; combinación de la probabilidad de un evento y sus consecuencias.</li>
                <li><strong>Control (Salvaguarda / Contramedida):</strong> Medida que modifica el riesgo (preventivo, detectivo, correctivo o disuasorio).</li>
                <li><strong>Declaración de Aplicabilidad (SoA):</strong> Documento obligatorio que enumera los controles necesarios, justifica inclusiones/exclusiones e indica su estado de implementación.</li>
                <li><strong>Riesgo Residual:</strong> Riesgo remanente después del tratamiento del riesgo.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-sync-alt me-2"></i>3.2 Ciclo Deming PHVA (PDCA) aplicado al SGSI</h4>
            <p>La arquitectura de las cláusulas 4 a 10 de ISO/IEC 27001:2022 sigue el ciclo de mejora continua de Deming:</p>
            <div class="row g-3 my-2">
                <div class="col-md-6">
                    <div class="p-3 rounded border-start border-4 border-success bg-light h-100">
                        <h6 class="text-success fw-bold">PLANEAR (Plan) — Cláusulas 4, 5, 6 y 7</h6>
                        <p class="small mb-0">Establecer el SGSI: comprender el contexto y partes interesadas (4), liderazgo y política (5), evaluación/tratamiento de riesgos y objetivos (6), y asegurar recursos, competencia, conciencia y documentación (7).</p>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="p-3 rounded border-start border-4 border-danger bg-light h-100">
                        <h6 class="text-danger fw-bold">HACER (Do) — Cláusula 8</h6>
                        <p class="small mb-0">Implementar y operar el SGSI: ejecutar la planificación y el control operacional (8.1), realizar evaluaciones periódicas de riesgos (8.2) e implementar el plan de tratamiento de riesgos y controles (8.3).</p>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="p-3 rounded border-start border-4 border-primary bg-light h-100">
                        <h6 class="text-primary fw-bold">VERIFICAR (Check) — Cláusula 9</h6>
                        <p class="small mb-0">Monitorear y revisar el desempeño del SGSI: seguimiento, medición, análisis y evaluación (9.1), auditorías internas a intervalos planificados (9.2) y revisión por la Alta Dirección (9.3).</p>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="p-3 rounded border-start border-4 border-info bg-light h-100">
                        <h6 class="text-info fw-bold">ACTUAR (Act) — Cláusula 10</h6>
                        <p class="small mb-0">Mantener y mejorar el SGSI: impulsar la mejora continua (10.1) y gestionar no conformidades mediante correcciones y acciones correctivas que eliminen la causa raíz (10.2).</p>
                    </div>
                </div>
            </div>
        """,
    },
    {
        "id": "modulo_4",
        "numero": "04",
        "titulo": "Contexto Organizacional",
        "subtitulo": "Cláusula 4: Contexto interno/externo, partes interesadas, alcance y SGSI",
        "icono": "fa-building",
        "color": "success",
        "clausula": "Cláusula 4 (4.1 – 4.4)",
        "subtemas": [
            "4.1 Comprensión de la Organización y su Contexto",
            "Taller: Determinar el contexto usando Matriz FODA",
            "4.2 Necesidades y Expectativas de las Partes Interesadas",
            "4.3 Determinación del Alcance del SGSI",
            "4.4 Sistema de Gestión de la Seguridad de la Información",
            "Taller: Definir el alcance del SGSI",
        ],
        "lectura_relacionada": [
            {"titulo": "Norma ISO/IEC 27001:2022 (Cláusula 4)", "norma": "NTP-ISO-IEC-27001-2022"},
        ],
        "taller_id": "taller_1_foda",
        "puntos_clave_examen": [
            "Cláusula 4.3 exige explícitamente que el Alcance del SGSI esté disponible como INFORMACIÓN DOCUMENTADA.",
            "Al definir el alcance (4.3) se deben considerar: a) cuestiones de 4.1, b) requisitos de 4.2, y c) interfaces y dependencias entre actividades propias y de otras organizaciones.",
            "En ISO/IEC 27001:2022 se agregó en 4.2 c) determinar cuáles requisitos de las partes interesadas se abordarán a través del SGSI.",
            "En 4.4 (2022) se incorporó explícitamente gestionar 'los procesos necesarios y sus interacciones'.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-globe me-2"></i>4.1 Comprensión de la Organización y su Contexto</h4>
            <p>La organización debe determinar las <strong>cuestiones externas e internas</strong> pertinentes para su propósito y que afectan su capacidad para lograr los resultados previstos de su SGSI (alineado con ISO 31000:2018).</p>
            <ul>
                <li><strong>Contexto Interno:</strong> Cultura organizacional, estructura, gobierno, capacidades, recursos, situación financiera, licenciamiento de software, procesos internos y clima laboral.</li>
                <li><strong>Contexto Externo:</strong> Entorno legal y regulatorio, competencia del mercado, amenazas cibernéticas, desastres naturales, factores políticos, económicos, sociales y tecnológicos (análisis <strong>PESTEL</strong> y matriz <strong>FODA</strong>).</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-users me-2"></i>4.2 Partes Interesadas y sus Requisitos</h4>
            <p>Una <em>parte interesada</em> es una persona u organización que puede afectar, verse afectada o percibirse como afectada por una decisión o actividad. La organización debe determinar:</p>
            <ol type="a">
                <li>Las partes interesadas relevantes para el SGSI (clientes, proveedores, reguladores, gobierno, accionistas, Alta Dirección, empleados, contratistas).</li>
                <li>Los requisitos pertinentes de estas partes (leyes, regulaciones, contratos, acuerdos de nivel de servicio).</li>
                <li><strong>Cuáles de estos requisitos se abordarán a través del SGSI</strong> (requisito reforzado en la edición 2022).</li>
            </ol>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-bullseye me-2"></i>4.3 Determinación del Alcance del SGSI</h4>
            <p>La organización debe determinar los <strong>límites y la aplicabilidad</strong> del SGSI considerando:</p>
            <ul>
                <li>Las cuestiones externas e internas (4.1) y los requisitos de las partes interesadas (4.2).</li>
                <li>Las <strong>interfaces y dependencias</strong> entre actividades realizadas por la organización y las llevadas a cabo por terceros (proveedores cloud, outsourcing, etc.).</li>
                <li>Perspectivas: ubicación geográfica/física, unidades organizacionales, procesos de negocio y límites tecnológicos.</li>
            </ul>
            <div class="alert alert-info py-2">
                <i class="fas fa-file-alt me-1"></i> <strong>Información documentada obligatoria:</strong> El alcance del SGSI debe mantenerse disponible como información documentada. Cualquier exclusión debe estar plenamente justificada sin omitir interfaces críticas.
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-project-diagram me-2"></i>4.4 Sistema de Gestión de la Seguridad de la Información</h4>
            <p>La organización debe <strong>establecer, implementar, mantener y mejorar continuamente</strong> un SGSI, <em>incluyendo los procesos necesarios y sus interacciones</em>, de acuerdo con los requisitos de ISO/IEC 27001:2022.</p>
        """,
    },
    {
        "id": "modulo_5",
        "numero": "05",
        "titulo": "Liderazgo",
        "subtitulo": "Cláusula 5: Compromiso de la Alta Dirección, Política y Roles",
        "icono": "fa-user-tie",
        "color": "warning",
        "clausula": "Cláusula 5 (5.1 – 5.3)",
        "subtemas": [
            "5.1 Liderazgo y compromiso",
            "5.2 Política de Seguridad de la Información",
            "5.3 Roles, Responsabilidades y Autoridades en la Organización",
        ],
        "lectura_relacionada": [
            {"titulo": "Norma ISO/IEC 27001:2022 (Cláusula 5)", "norma": "NTP-ISO-IEC-27001-2022"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "La Alta Dirección es responsable directa del compromiso con el SGSI; puede asignar funciones operativas, pero NO delegar la rendición de cuentas.",
            "La Política de Seguridad (5.2) debe contener: adecuación al propósito, objetivos o marco para establecerlos, compromiso de cumplir requisitos aplicables y compromiso de mejora continua.",
            "La Política debe estar documentada, comunicarse internamente y estar disponible para partes interesadas pertinentes.",
            "En 5.3, la Alta Dirección asigna responsabilidad y autoridad para: a) asegurar conformidad con la norma, y b) informar a la Alta Dirección sobre el desempeño del SGSI.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-crown me-2"></i>5.1 Liderazgo y Compromiso</h4>
            <p>La Alta Dirección debe demostrar liderazgo y compromiso respecto al SGSI asegurando:</p>
            <ul>
                <li>Que la política y los objetivos de seguridad sean compatibles con la <strong>dirección estratégica</strong> de la organización.</li>
                <li>La <strong>integración</strong> de los requisitos del SGSI en los procesos del negocio.</li>
                <li>La disponibilidad de los <strong>recursos necesarios</strong> para el SGSI.</li>
                <li>La comunicación de la importancia de una gestión eficaz de la seguridad y la conformidad con el SGSI.</li>
                <li>Que el SGSI logre sus resultados previstos, dirigiendo y apoyando a las personas.</li>
                <li>La promoción de la <strong>mejora continua</strong> y el apoyo a otros roles de gestión pertinentes.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-file-signature me-2"></i>5.2 Política de Seguridad de la Información</h4>
            <p>Documento de alto nivel aprobado por la Alta Dirección que expresa formalmente sus intenciones y dirección. Debe:</p>
            <div class="row g-2 my-2">
                <div class="col-md-6">
                    <div class="p-3 bg-light rounded border h-100">
                        <strong>Contenido obligatorio (a–d):</strong>
                        <ul class="small mb-0 mt-1">
                            <li>Ser adecuada al propósito de la organización.</li>
                            <li>Incluir objetivos de seguridad o un marco para establecerlos (6.2).</li>
                            <li>Incluir el compromiso de satisfacer los requisitos aplicables.</li>
                            <li>Incluir el compromiso de mejora continua del SGSI.</li>
                        </ul>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="p-3 bg-light rounded border h-100">
                        <strong>Gestión obligatoria (e–g):</strong>
                        <ul class="small mb-0 mt-1">
                            <li>Estar disponible como <strong>información documentada</strong>.</li>
                            <li>Comunicarse dentro de la organización (inducción, intranet, correo, sensibilización).</li>
                            <li>Estar disponible para las partes interesadas, según sea apropiado.</li>
                        </ul>
                    </div>
                </div>
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-sitemap me-2"></i>5.3 Roles, Responsabilidades y Autoridades</h4>
            <p>La Alta Dirección debe asegurarse de que las responsabilidades y autoridades pertinentes a la seguridad de la información se asignen y comuniquen dentro de la organización, específicamente para:</p>
            <ol type="a">
                <li>Asegurarse de que el SGSI es conforme con los requisitos de ISO/IEC 27001:2022.</li>
                <li>Informar a la Alta Dirección sobre el desempeño (comportamiento) del SGSI.</li>
            </ol>
            <p class="small text-muted"><em>Buena práctica CertiProf:</em> Conformar un Comité SGSI multidisciplinario (Alta Dirección, TI, Legal, RR.HH., Finanzas) y asegurar independencia jerárquica del Oficial de Seguridad de la Información (CISO) respecto a TI para garantizar segregación de funciones.</p>
        """,
    },
    {
        "id": "modulo_6",
        "numero": "06",
        "titulo": "Planificación y Gestión de Riesgos",
        "subtitulo": "Cláusula 6: Riesgos, Oportunidades, ISO 31000, SoA y Objetivos de SI",
        "icono": "fa-shield-virus",
        "color": "danger",
        "clausula": "Cláusula 6 (6.1 – 6.3) e ISO 31000",
        "subtemas": [
            "6.1 Acciones para tratar los Riesgos y las Oportunidades (6.1.1, 6.1.2, 6.1.3)",
            "Estructura de la Norma ISO 31000 de Gestión de Riesgos - Directrices",
            "Taller: Definir la Declaración de Aplicabilidad (SoA) para 5 Controles del Anexo A",
            "6.2 Objetivos de Seguridad de la Información y Planificación para su consecución",
            "Taller: Definir los Objetivos de Seguridad de la Información",
            "6.3 Planificación de cambios (novedad 2022)",
        ],
        "lectura_relacionada": [
            {"titulo": "Norma ISO 31000:2018 Gestión de Riesgos", "norma": "ISO-31000-2018"},
            {"titulo": "Guía Gestión de Riesgos ISO 27005", "norma": "28431_NTP-ISO-IEC 27005"},
        ],
        "taller_id": "taller_3_soa",
        "puntos_clave_examen": [
            "6.1.2 exige criterios de aceptación del riesgo y criterios de evaluación que produzcan resultados consistentes, válidos y comparables, e identificar PROPIETARIOS DEL RIESGO.",
            "Las 4 estrategias de tratamiento de riesgos son: Mitigar (Modificar), Asumir (Retener), Transferir (Compartir) y Evitar.",
            "La Declaración de Aplicabilidad (SoA - 6.1.3 d) es obligatoria y debe incluir: controles necesarios, justificación de inclusión, estado de implementación y justificación de exclusión de cualquier control del Anexo A.",
            "Los propietarios de los riesgos deben aprobar el Plan de Tratamiento de Riesgos y aceptar formalmente los riesgos residuales (6.1.3 f).",
            "Cláusula 6.3 (Planificación de cambios) es un requisito nuevo en ISO/IEC 27001:2022: los cambios al SGSI deben llevarse a cabo de manera planificada.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-exclamation-triangle me-2"></i>6.1 Acciones para tratar Riesgos y Oportunidades</h4>
            <p>Considerando el contexto (4.1) y los requisitos de partes interesadas (4.2), la organización determina riesgos y oportunidades para asegurar que el SGSI logre sus resultados, prevenir/reducir efectos no deseados y lograr mejora continua.</p>

            <h5 class="mt-3 text-secondary">6.1.2 Evaluación de Riesgos de Seguridad de la Información</h5>
            <ol>
                <li><strong>Criterios:</strong> Establecer criterios de aceptación de riesgos y criterios de evaluación.</li>
                <li><strong>Consistencia:</strong> Asegurar que evaluaciones sucesivas produzcan resultados consistentes, válidos y comparables.</li>
                <li><strong>Identificación:</strong> Identificar riesgos de pérdida de <em>Confidencialidad, Integridad y Disponibilidad</em> e identificar a los <strong>propietarios de los riesgos</strong>.</li>
                <li><strong>Análisis:</strong> Evaluar consecuencias potenciales (impacto), probabilidad realista y determinar el <strong>Nivel de Riesgo = Probabilidad × Impacto</strong>.</li>
                <li><strong>Valoración:</strong> Comparar los resultados con los criterios establecidos y priorizar riesgos para su tratamiento.</li>
            </ol>

            <h5 class="mt-3 text-secondary">6.1.3 Tratamiento de Riesgos y Declaración de Aplicabilidad (SoA)</h5>
            <p>Las <strong>4 estrategias de tratamiento</strong> son: <strong>Mitigar</strong> (aplicar controles), <strong>Evitar</strong> (eliminar la actividad), <strong>Transferir/Compartir</strong> (seguros o terceros) y <strong>Asumir/Retener</strong> (decisión informada).</p>
            <div class="alert alert-warning">
                <strong>Declaración de Aplicabilidad (SoA — Statement of Applicability):</strong> Tras determinar los controles necesarios y compararlos contra el <strong>Anexo A</strong> (para no omitir controles necesarios), se debe elaborar la SoA conteniendo:
                <ul class="mb-0 mt-1 small">
                    <li>Los controles necesarios (6.1.3 b y c).</li>
                    <li>La <strong>justificación de las inclusiones</strong>.</li>
                    <li>Si los controles necesarios están <strong>implementados o no</strong>.</li>
                    <li>La <strong>justificación de las exclusiones</strong> de cualquiera de los 93 controles del Anexo A.</li>
                </ul>
            </div>
            <p>Finalmente se formula el <strong>Plan de Tratamiento de Riesgos</strong> y se obtiene la aprobación del plan y la <strong>aceptación de los riesgos residuales</strong> por los propietarios de los riesgos. Ambos procesos (6.1.2 y 6.1.3) exigen <em>información documentada</em>.</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-compass me-2"></i>Estructura de ISO 31000:2018 (Gestión de Riesgos)</h4>
            <p>ISO/IEC 27001 alinea su proceso de riesgos con <strong>ISO 31000</strong>, la norma genérica de directrices para cualquier tipo de riesgo y sector, estructurada en: <strong>Alcance, contexto y criterios → Evaluación del riesgo (Identificación, Análisis, Valoración) → Tratamiento del riesgo</strong>, acompañados continuamente por <em>Comunicación y consulta</em>, <em>Seguimiento y revisión</em>, y <em>Registro e informe</em>.</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-bullseye me-2"></i>6.2 Objetivos de Seguridad y 6.3 Planificación de Cambios</h4>
            <p>Los objetivos de seguridad (6.2) deben ser coherentes con la política, medibles (si es posible), considerar requisitos y riesgos, ser objeto de seguimiento, comunicados, actualizados y documentados. Su planificación debe definir: <strong>qué se va a hacer, qué recursos se requieren, quién será responsable, cuándo finalizará y cómo se evaluarán los resultados</strong>.</p>
            <p><strong>Cláusula 6.3 (Novedad 2022):</strong> Cuando la organización determine la necesidad de cambios en el SGSI, estos deben llevarse a cabo de manera <strong>planificada</strong>.</p>
        """,
    },
    {
        "id": "modulo_7",
        "numero": "07",
        "titulo": "Soporte (Apoyo)",
        "subtitulo": "Cláusula 7: Recursos, Competencia, Concienciación, Comunicación e Información Documentada",
        "icono": "fa-hands-helping",
        "color": "info",
        "clausula": "Cláusula 7 (7.1 – 7.5)",
        "subtemas": [
            "7.1 Recursos",
            "7.2 Competencia",
            "7.3 Concienciación",
            "7.4 Comunicación",
            "7.5 Información Documentada (7.5.1, 7.5.2, 7.5.3)",
        ],
        "lectura_relacionada": [
            {"titulo": "Norma ISO/IEC 27001:2022 (Cláusula 7)", "norma": "NTP-ISO-IEC-27001-2022"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "7.2 exige conservar información documentada como evidencia de la competencia (educación, formación o experiencia).",
            "7.3 (Concienciación) aplica a TODAS las personas bajo el control de la organización (incluidos contratistas): deben conocer la política, su contribución y las implicaciones de no cumplir.",
            "7.4 (2022) simplificó la comunicación a: qué comunicar, cuándo comunicar, con quién comunicarse y cómo comunicarse.",
            "7.5.3 exige controlar distribución, acceso, recuperación, uso, almacenamiento, preservación, control de cambios (versiones), retención y disposición — incluyendo documentos de origen externo.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-coins me-2"></i>7.1 Recursos y 7.2 Competencia</h4>
            <ul>
                <li><strong>7.1 Recursos:</strong> Determinar y proporcionar los recursos (financieros, humanos, tecnológicos, infraestructura y tiempo) necesarios para establecer, implementar, mantener y mejorar continuamente el SGSI.</li>
                <li><strong>7.2 Competencia:</strong> Determinar la competencia necesaria de quienes realizan trabajos que afectan el desempeño de seguridad; asegurar dicha competencia mediante <em>educación, formación o experiencia</em>; tomar acciones para adquirir competencia y evaluar su eficacia; y <strong>conservar información documentada como evidencia</strong>.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-brain me-2"></i>7.3 Concienciación y 7.4 Comunicación</h4>
            <ul>
                <li><strong>7.3 Concienciación:</strong> Las personas que trabajan bajo el control de la organización deben ser conscientes de:
                    <ol type="a">
                        <li>La política de seguridad de la información.</li>
                        <li>Su contribución a la eficacia del SGSI, incluidos los beneficios de mejorar el desempeño.</li>
                        <li>Las implicaciones de no cumplir con los requisitos del SGSI.</li>
                    </ol>
                </li>
                <li><strong>7.4 Comunicación:</strong> Determinar la necesidad de comunicaciones internas y externas pertinentes al SGSI definiendo: <strong>qué comunicar, cuándo comunicar, con quién comunicarse y cómo comunicarse</strong>.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-folder-open me-2"></i>7.5 Información Documentada</h4>
            <ul>
                <li><strong>7.5.1 Generalidades:</strong> Incluye la información documentada requerida por la norma y la que la organización determine necesaria (su alcance varía según tamaño, complejidad de procesos y competencia del personal).</li>
                <li><strong>7.5.2 Creación y actualización:</strong> Asegurar identificación y descripción (título, fecha, autor, referencia), formato y soporte (idioma, software, papel/electrónico), y revisión/aprobación de idoneidad y adecuación.</li>
                <li><strong>7.5.3 Control de la información documentada:</strong> Garantizar disponibilidad y protección adecuada (confidencialidad, integridad, uso indebido), gestionando: distribución, acceso, recuperación, uso, almacenamiento/preservación, control de cambios (versionado), retención y disposición. También debe identificarse y controlarse la información documentada de <strong>origen externo</strong>.</li>
            </ul>
        """,
    },
    {
        "id": "modulo_8",
        "numero": "08",
        "titulo": "Operación",
        "subtitulo": "Cláusula 8: Control operacional, evaluación y tratamiento de riesgos en operación",
        "icono": "fa-cogs",
        "color": "dark",
        "clausula": "Cláusula 8 (8.1 – 8.3)",
        "subtemas": [
            "8.1 Planificación y Control Operacional",
            "8.2 Evaluación de los Riesgos para la Seguridad de la Información",
            "8.3 Tratamiento de los Riesgos para la Seguridad de la Información",
            "Flujo integral de Evaluación y Tratamiento de Riesgos (ISO 27005)",
        ],
        "lectura_relacionada": [
            {"titulo": "Gestión de Riesgos ISO/IEC 27005", "norma": "28431_NTP-ISO-IEC 27005"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "Cláusula 8 corresponde a la fase HACER (Do) del ciclo PHVA: llevar a la operación real lo planificado en la Cláusula 6.",
            "8.1 exige controlar procesos, productos o servicios provistos externamente que sean pertinentes para el SGSI (no se pueden excluir de control simplemente por estar tercerizados).",
            "8.2 exige realizar evaluaciones de riesgos a intervalos planificados Y cuando se propongan o produzcan cambios significativos.",
            "Tanto 8.2 (resultados de apreciaciones de riesgos) como 8.3 (resultados del tratamiento de riesgos) exigen conservar información documentada.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-sliders-h me-2"></i>8.1 Planificación y Control Operacional</h4>
            <p>La organización debe planificar, implementar y controlar los procesos necesarios para cumplir los requisitos e implementar las acciones determinadas en la Cláusula 6, mediante:</p>
            <ul>
                <li>El establecimiento de <strong>criterios para los procesos</strong> y la implementación de su control conforme a dichos criterios.</li>
                <li>La disponibilidad de <strong>información documentada</strong> suficiente para tener confianza en que los procesos se ejecutaron según lo previsto.</li>
                <li>El <strong>control de los cambios planificados</strong> y la revisión de las consecuencias de cambios no intencionados, tomando acciones para mitigar efectos adversos.</li>
                <li>El aseguramiento de que los <strong>procesos, productos o servicios provistos de forma externa</strong> pertinentes al SGSI estén controlados.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-chart-area me-2"></i>8.2 Evaluación de Riesgos en Operación</h4>
            <p>La organización debe ejecutar las evaluaciones de riesgos de seguridad de la información:</p>
            <ul>
                <li>A <strong>intervalos planificados</strong> (por ejemplo, anualmente), y</li>
                <li>Cuando se <strong>propongan o se produzcan modificaciones importantes</strong> (nuevos sistemas, cambios regulatorios, incidentes mayores), teniendo en cuenta los criterios de 6.1.2 a).</li>
                <li>Debe <strong>conservar información documentada</strong> de los resultados de las evaluaciones de riesgos.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-tasks me-2"></i>8.3 Tratamiento de Riesgos en Operación</h4>
            <p>La organización debe <strong>implementar el plan de tratamiento de riesgos</strong> (selección de controles → implantación → verificación → indicadores de eficacia) y <strong>conservar información documentada</strong> de los resultados del tratamiento.</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-project-diagram me-2"></i>Flujo Integral de Evaluación y Tratamiento (ISO 27005)</h4>
            <p>Ciclo operativo paso a paso: <strong>1.</strong> Enfoque de gestión del riesgo → <strong>2.</strong> Metodología y criterios de aceptación → <strong>3.</strong> Identificación de activos, amenazas, vulnerabilidades y controles existentes → <strong>4.</strong> Análisis de riesgo (Probabilidad × Impacto) → <strong>5.</strong> Evaluación contra criterios (matriz de calor: Baja, Moderada, Alta, Extrema) → <strong>6.</strong> Tratamiento (Mitigar/Evitar/Transferir/Asumir) → <strong>7.</strong> Aceptación del riesgo residual.</p>
        """,
    },
    {
        "id": "modulo_9",
        "numero": "09",
        "titulo": "Evaluación del Desempeño",
        "subtitulo": "Cláusula 9: Medición, Auditoría Interna, Conceptos de Auditoría y Revisión por la Dirección",
        "icono": "fa-chart-line",
        "color": "primary",
        "clausula": "Cláusula 9 (9.1 – 9.3)",
        "subtemas": [
            "9.1 Seguimiento, Medición, Análisis y Evaluación",
            "9.2 Auditoría Interna (9.2.1 Generalidades y 9.2.2 Programa de auditoría)",
            "Conceptos esenciales de Auditoría (Evidencia objetiva, Criterios, Alcance, Tipos)",
            "9.3 Revisión por la Dirección (9.3.1, 9.3.2 Entradas, 9.3.3 Resultados)",
        ],
        "lectura_relacionada": [
            {"titulo": "Directrices de Auditoría ISO 19011:2018", "norma": "ISO-19011-2018"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "En 9.1, los métodos de seguimiento y medición deben producir resultados COMPARABLES y REPRODUCIBLES para ser considerados válidos.",
            "En 9.2, la organización puede establecer UNO O VARIOS programas de auditoría interna (no exige un único programa), asegurando objetividad e imparcialidad.",
            "La Revisión por la Dirección (9.3) se realiza 'a intervalos planificados' (la norma NO fija obligatoriamente cada 6 meses).",
            "En ISO/IEC 27001:2022, 9.3.2 c) añadió explícitamente considerar los 'cambios en las necesidades y expectativas de las partes interesadas relevantes para el SGSI'.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-tachometer-alt me-2"></i>9.1 Seguimiento, Medición, Análisis y Evaluación</h4>
            <p>La organización debe evaluar el desempeño de la seguridad de la información y la eficacia del SGSI, determinando:</p>
            <ol type="a">
                <li><strong>Qué</strong> necesita seguimiento y medición (incluidos procesos y controles).</li>
                <li>Los <strong>métodos</strong> de seguimiento, medición, análisis y evaluación que aseguren resultados válidos (<em>comparables y reproducibles</em>).</li>
                <li><strong>Cuándo</strong> se realiza el seguimiento/medición y <strong>quién</strong> lo realiza.</li>
                <li><strong>Cuándo</strong> se analizan y evalúan los resultados y <strong>quién</strong> los analiza y evalúa.</li>
            </ol>
            <p class="small"><em>Información documentada obligatoria:</em> Debe mantenerse evidencia documentada de los resultados de seguimiento y medición.</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-search me-2"></i>9.2 Auditoría Interna y Conceptos de Auditoría</h4>
            <p><strong>Auditoría:</strong> Proceso sistemático, independiente y documentado para obtener <em>evidencia objetiva</em> y evaluarla objetivamente para determinar en qué medida se cumplen los <em>criterios de auditoría</em>.</p>
            <ul>
                <li><strong>Auditoría de Primera Parte (Interna):</strong> Realizada por o en nombre de la propia organización (9.2) para verificar conformidad con requisitos propios e ISO 27001 y confirmar implementación eficaz.</li>
                <li><strong>Auditoría de Segunda Parte:</strong> Realizada por clientes u otras partes interesadas externas (ej. auditoría a proveedores).</li>
                <li><strong>Auditoría de Tercera Parte:</strong> Realizada por un organismo independiente acreditado (certificación o auditoría regulatoria).</li>
            </ul>
            <p>El <strong>Programa de Auditoría Interna (9.2.2)</strong> define frecuencia, métodos, responsabilidades, planificación e informes; considera importancia de procesos y resultados previos; asegura objetividad e imparcialidad de los auditores; reporta resultados a los gerentes pertinentes; y conserva <em>información documentada</em> del programa y resultados.</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-clipboard-check me-2"></i>9.3 Revisión por la Dirección</h4>
            <p>La Alta Dirección revisa el SGSI <strong>a intervalos planificados</strong> para asegurar su <em>conveniencia, adecuación y eficacia continuas</em>.</p>
            <ul>
                <li><strong>Entradas obligatorias (9.3.2):</strong> Estado de acciones previas; cambios en cuestiones externas/internas; cambios en necesidades y expectativas de partes interesadas (<em>nuevo 2022</em>); retroalimentación del desempeño (tendencias en no conformidades/acciones correctivas, medición, auditorías y cumplimiento de objetivos); retroalimentación de partes interesadas; resultados de evaluación de riesgos y estado del plan de tratamiento; y oportunidades de mejora continua.</li>
                <li><strong>Resultados (9.3.3):</strong> Decisiones relacionadas con oportunidades de mejora continua y cualquier necesidad de cambio al SGSI. Se debe conservar <strong>información documentada</strong> (actas de revisión por la dirección).</li>
            </ul>
        """,
    },
    {
        "id": "modulo_10",
        "numero": "10",
        "titulo": "Mejora",
        "subtitulo": "Cláusula 10: Mejora continua, No conformidades y Acciones correctivas",
        "icono": "fa-arrow-up",
        "color": "success",
        "clausula": "Cláusula 10 (10.1 – 10.2)",
        "subtemas": [
            "10.1 Mejora continua",
            "10.2 No conformidad y acciones correctivas",
        ],
        "lectura_relacionada": [
            {"titulo": "Norma ISO/IEC 27001:2022 (Cláusula 10)", "norma": "NTP-ISO-IEC-27001-2022"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "En ISO/IEC 27001:2022 se invirtió el orden de la Cláusula 10 respecto a 2013: ahora 10.1 es Mejora continua y 10.2 es No conformidad y acciones correctivas.",
            "Corrección ≠ Acción Correctiva: la corrección controla/elimina el síntoma detectado; la acción correctiva elimina la CAUSA RAÍZ para evitar que vuelva a ocurrir.",
            "Se debe conservar información documentada como evidencia de: la naturaleza de las no conformidades, las acciones tomadas y los resultados de cualquier acción correctiva.",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-chart-line me-2"></i>10.1 Mejora Continua</h4>
            <p>La organización debe <strong>mejorar continuamente la idoneidad, adecuación y eficacia</strong> del Sistema de Gestión de la Seguridad de la Información (SGSI).</p>
            <p class="small text-muted"><em>Nota de actualización 2022:</em> En la versión ISO/IEC 27001:2013 la mejora continua era 10.2 y no conformidades era 10.1; en la edición 2022 se armonizó con el nuevo Anexo SL pasando a ser <strong>10.1 Mejora continua</strong> y <strong>10.2 No conformidad y acciones correctivas</strong>.</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-tools me-2"></i>10.2 No Conformidad y Acciones Correctivas</h4>
            <p>Una <strong>No Conformidad</strong> es el <em>incumplimiento de un requisito</em> (de la norma, legal, contractual o interno). Cuando ocurre, la organización debe:</p>
            <ol type="a">
                <li><strong>Reaccionar ante la no conformidad</strong> y, según aplique: llevar a cabo acciones para controlarla y corregirla (<em>corrección inmediata</em>) y hacer frente a las consecuencias.</li>
                <li><strong>Evaluar la necesidad de acciones para eliminar las causas</strong> (análisis de causa raíz) con el fin de que no vuelva a ocurrir ni ocurra en otra parte, revisando la NC, determinando sus causas y evaluando si existen NC similares o potenciales.</li>
                <li><strong>Implementar</strong> cualquier acción correctiva necesaria.</li>
                <li><strong>Revisar la eficacia</strong> de las acciones correctivas tomadas.</li>
                <li>Si es necesario, <strong>hacer cambios al SGSI</strong>.</li>
            </ol>
            <div class="alert alert-success py-2">
                <i class="fas fa-file-alt me-1"></i> <strong>Información documentada obligatoria:</strong> Conservar evidencia de: <strong>f)</strong> la naturaleza de las no conformidades y cualquier acción posterior llevada a cabo, y <strong>g)</strong> los resultados de cualquier acción correctiva.
            </div>
        """,
    },
    {
        "id": "conclusiones",
        "numero": "FIN",
        "titulo": "Conclusiones y Resumen de Documentos Obligatorios",
        "subtitulo": "Filosofía de ISO 27001:2022, lista de verificación documental y preparación final",
        "icono": "fa-flag-checkered",
        "color": "primary",
        "clausula": "Síntesis Integral I27001F™",
        "subtemas": [
            "Filosofía basada en la gestión de riesgos",
            "Checklist de Información Documentada Obligatoria (Cláusulas 4–10)",
            "Resumen de novedades ISO/IEC 27001:2022 para el examen",
        ],
        "lectura_relacionada": [
            {"titulo": "Guía de Implementación SGSI", "norma": "0B-IMPLEMENATION-GUIDE"},
        ],
        "taller_id": None,
        "puntos_clave_examen": [
            "La filosofía central de ISO/IEC 27001 es la gestión sistemática de riesgos: identificar dónde están las amenazas/vulnerabilidades para tratarlas mediante controles proporcionales.",
            "Memoriza los documentos obligatorios principales: Alcance (4.3), Política (5.2), Proceso y resultados de Evaluación de Riesgos (6.1.2 / 8.2), Proceso y resultados de Tratamiento de Riesgos (6.1.3 / 8.3), SoA (6.1.3 d), Objetivos (6.2), Evidencia de Competencia (7.2), Seguimiento y Medición (9.1), Programa y Resultados de Auditoría Interna (9.2), Revisión por la Dirección (9.3) y No Conformidades/Acciones Correctivas (10.2).",
        ],
        "resumen_html": """
            <h4 class="text-primary border-bottom pb-2"><i class="fas fa-lightbulb me-2"></i>Filosofía Central de ISO/IEC 27001:2022</h4>
            <p>La norma ISO/IEC 27001 puede implementarse en cualquier organización al proporcionar una metodología estructurada para establecer y certificar un SGSI cuyo eje central es proteger la <strong>Confidencialidad, Integridad y Disponibilidad</strong> de la información. Esto se logra investigando los problemas potenciales que pueden afectar los activos (<em>evaluación de riesgos</em>) y definiendo medidas proporcionales para gestionarlos (<em>tratamiento de riesgos y controles del Anexo A</em>).</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-clipboard-list me-2"></i>Checklist de Información Documentada Obligatoria</h4>
            <div class="table-responsive">
                <table class="table table-sm table-striped table-bordered">
                    <thead class="table-primary">
                        <tr><th>Cláusula</th><th>Información Documentada Requerida</th></tr>
                    </thead>
                    <tbody>
                        <tr><td><strong>4.3</strong></td><td>Alcance del SGSI</td></tr>
                        <tr><td><strong>5.2</strong></td><td>Política de Seguridad de la Información</td></tr>
                        <tr><td><strong>6.1.2 / 8.2</strong></td><td>Proceso de evaluación de riesgos y resultados de las evaluaciones de riesgos</td></tr>
                        <tr><td><strong>6.1.3 / 8.3</strong></td><td>Proceso de tratamiento de riesgos, Plan de Tratamiento y resultados del tratamiento</td></tr>
                        <tr><td><strong>6.1.3 d)</strong></td><td>Declaración de Aplicabilidad (SoA)</td></tr>
                        <tr><td><strong>6.2</strong></td><td>Objetivos de Seguridad de la Información</td></tr>
                        <tr><td><strong>7.2</strong></td><td>Evidencia de la competencia del personal</td></tr>
                        <tr><td><strong>8.1</strong></td><td>Información documentada para tener confianza en la ejecución de procesos operacionales</td></tr>
                        <tr><td><strong>9.1</strong></td><td>Evidencia de los resultados de seguimiento y medición</td></tr>
                        <tr><td><strong>9.2</strong></td><td>Evidencia de la implementación del programa de auditoría y sus resultados</td></tr>
                        <tr><td><strong>9.3</strong></td><td>Evidencia de los resultados de las Revisiones por la Dirección</td></tr>
                        <tr><td><strong>10.2</strong></td><td>Naturaleza de las no conformidades, acciones posteriores y resultados de acciones correctivas</td></tr>
                    </tbody>
                </table>
            </div>
        """,
    },
]


FOUNDATION_TALLERES = [
    {
        "id": "taller_1_foda",
        "numero": 1,
        "modulo_ref": "Módulo 4 — Cláusula 4.1",
        "titulo": "Determinar el contexto de la organización usando Matriz FODA",
        "duracion": "25 minutos",
        "objetivo": "Identificar cuestiones internas (Fortalezas y Debilidades) y externas (Oportunidades y Amenazas) que afectan la capacidad del SGSI para alcanzar sus resultados previstos.",
        "escenario": (
            "Imagina una empresa de servicios financieros digitales (FinTech) con 120 empleados, "
            "operación híbrida (oficina central + trabajo remoto), infraestructura en nube pública (AWS) "
            "y clientes corporativos que exigen cumplimiento regulatorio de protección de datos."
        ),
        "tipo": "foda",
        "ejemplo_solucion": {
            "fortalezas": [
                "Compromiso visible de la Alta Dirección con presupuesto asignado a ciberseguridad.",
                "Infraestructura moderna en la nube con respaldos automatizados y cifrado activo.",
                "Equipo técnico de TI con experiencia en desarrollo seguro y monitoreo SIEM.",
            ],
            "debilidades": [
                "Ausencia de inventario completo y actualizado de activos de información.",
                "Falta de programa formal de concienciación anual contra phishing.",
                "Procedimientos de gestión de incidentes informales y no probados periódicamente.",
            ],
            "oportunidades": [
                "Certificación ISO/IEC 27001:2022 como diferenciador comercial para ganar licitaciones.",
                "Adopción de herramientas de automatización para cumplimiento y gestión de vulnerabilidades.",
                "Alianzas con proveedores cloud ya certificados en ISO 27001 / ISO 27017.",
            ],
            "amenazas": [
                "Incremento de ataques de ransomware y suplantación de identidad (phishing dirigido).",
                "Sanciones regulatorias por incumplimiento de leyes de protección de datos personales.",
                "Fallas o brechas de seguridad en proveedores externos críticos de la cadena de suministro TIC.",
            ],
        },
    },
    {
        "id": "taller_2_alcance",
        "numero": 2,
        "modulo_ref": "Módulo 4 — Cláusula 4.3",
        "titulo": "Definir el Alcance del SGSI",
        "duracion": "25 minutos",
        "objetivo": "Redactar un enunciado claro y auditable del Alcance del SGSI especificando límites organizacionales, físicos/geográficos, tecnológicos, interfaces con terceros y exclusiones justificadas.",
        "escenario": (
            "Usando la misma organización del Taller 1 (o tu propia empresa), define los límites del SGSI "
            "asegurando coherencia con 4.1 (contexto), 4.2 (partes interesadas) y las dependencias externas."
        ),
        "tipo": "alcance",
        "ejemplo_solucion": {
            "declaracion": (
                "El Sistema de Gestión de la Seguridad de la Información (SGSI) abarca los procesos de "
                "diseño, desarrollo, operación y soporte de la plataforma de pagos digitales, incluyendo la "
                "gestión de infraestructura en la nube y la atención al cliente corporativo."
            ),
            "limites_fisicos": "Sede principal (Oficinas Corporativas, Pisos 4 y 5) y modalidad de trabajo remoto controlado.",
            "limites_org": "Gerencia de Tecnología, Seguridad de la Información, Operaciones, Desarrollo de Software y Recursos Humanos.",
            "limites_tec": "Entornos productivos AWS, repositorios Git, ERP financiero, sistema de tickets y estaciones de trabajo corporativas.",
            "interfaces": "Proveedor cloud (AWS), pasarela bancaria externa y proveedor de soporte de mesa de ayuda nivel 1.",
            "exclusiones": "Oficina comercial de representación en sucursal regional (sin acceso a bases de datos de clientes ni redes productivas).",
        },
    },
    {
        "id": "taller_3_soa",
        "numero": 3,
        "modulo_ref": "Módulo 6 — Cláusula 6.1.3 d)",
        "titulo": "Definir la Declaración de Aplicabilidad (SoA) para 5 Controles del Anexo A",
        "duracion": "25 minutos",
        "objetivo": "Practicar el diligenciamiento de una Declaración de Aplicabilidad seleccionando 5 controles del Anexo A de ISO/IEC 27001:2022, determinando su aplicabilidad, estado de implementación y justificación técnica.",
        "escenario": (
            "Completa la matriz SoA para 5 controles del Anexo A (incluye al menos 1 control marcado como "
            "'NO aplicable' con una justificación válida de exclusión, como sugiere CertiProf en el ejemplo 7.10)."
        ),
        "tipo": "soa",
        "ejemplo_solucion": [
            {"control": "5.1 Políticas de seguridad de la información", "aplicable": "SI", "implementado": "SI", "justificacion": "Requisito contractual, normativo y base de gobierno del SGSI."},
            {"control": "5.23 Seguridad para el uso de servicios en la nube", "aplicable": "SI", "implementado": "En proceso", "justificacion": "Resultado de evaluación de riesgos: plataforma productiva alojada 100% en AWS."},
            {"control": "6.7 Trabajo remoto", "aplicable": "SI", "implementado": "SI", "justificacion": "Mitigación de riesgo de fuga de datos debido a esquema laboral híbrido."},
            {"control": "7.10 Medios de almacenamiento", "aplicable": "NO", "implementado": "N/A", "justificacion": "Exclusión justificada: puertos USB bloqueados por GPO y operación 100% digital sin medios físicos extraíbles."},
            {"control": "8.28 Codificación segura", "aplicable": "SI", "implementado": "SI", "justificacion": "Requerido por tratamiento de riesgos en desarrollo interno de software financiero."},
        ],
    },
    {
        "id": "taller_4_objetivos",
        "numero": 4,
        "modulo_ref": "Módulo 6 — Cláusula 6.2",
        "titulo": "Definir los Objetivos de Seguridad de la Información",
        "duracion": "25 minutos",
        "objetivo": "Formular objetivos de seguridad medibles y coherentes con la política, planificando qué se hará, recursos, responsable, plazo e indicador de evaluación (modelo CertiProf SOC).",
        "escenario": (
            "Formula al menos dos objetivos de seguridad alineados con los requisitos de la Cláusula 6.2 "
            "(coherentes, medibles, con meta, umbrales de aceptación, periodicidad y responsable)."
        ),
        "tipo": "objetivos",
        "ejemplo_solucion": [
            {
                "objetivo": "Cumplimiento contractual de SLA de atención de incidentes críticos del SOC",
                "indicador": "% de incumplimiento de SLA en incidentes críticos",
                "meta": "≤ 5% mensual",
                "umbrales": "Bueno: ≤5% | Regular: 6%–7% | Malo: ≥8%",
                "recursos": "Herramienta SIEM, equipo SOC 24x7, procedimiento de escalamiento",
                "responsable": "Jefe de SOC / Oficial de Seguridad de la Información",
                "plazo": "Evaluación mensual — revisión anual",
            },
            {
                "objetivo": "Fortalecer la cultura de ciberseguridad reduciendo vulnerabilidad ante phishing",
                "indicador": "% de colaboradores capacitados y aprobados en concienciación anual",
                "meta": "≥ 95% del personal activo",
                "umbrales": "Bueno: ≥95% | Regular: 85%–94% | Malo: <85%",
                "recursos": "Plataforma LMS, material de capacitación, simulador de phishing",
                "responsable": "Oficial de Seguridad + Gestión Humana",
                "plazo": "Trimestre 4 del año fiscal en curso",
            },
        ],
    },
    {
        "id": "taller_5_glosario",
        "numero": 5,
        "modulo_ref": "Anexo 1 — Términos y Definiciones",
        "titulo": "Revisión de los 90 Términos y Definiciones de Seguridad de la Información",
        "duracion": "25 minutos",
        "objetivo": "Dominar el vocabulario oficial de la serie ISO/IEC 27000 y el Suplemento N°1 Glosario 27001 de CertiProf mediante estudio guiado y flashcards interactivas.",
        "escenario": (
            "Utiliza el modo Flashcards / Autoevaluación de la pestaña 'Glosario (90 Términos)' para "
            "repasar las definiciones oficiales en español e inglés, poniendo especial énfasis en riesgos, "
            "controles, auditoría y principios de seguridad."
        ),
        "tipo": "glosario",
        "ejemplo_solucion": None,
    },
]
