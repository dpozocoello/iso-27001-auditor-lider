"""
Guía de Estudio Exhaustiva y Detallada para el Examen de Certificación: ISO 27001 Lead Auditor.
Estructurada pedagógicamente para cubrir las áreas críticas, cláusulas normativas y procesos de auditoría (ISO 19011) en profundidad extrema.
"""

resumenes_dias = {
    "dia_1": {
        "titulo": "Día 1: Arquitectura Normativa y Cláusulas Fundamentales",
        "icono": "fa-landmark",
        "contenido": """
            <div class="mb-4 text-center">
                <img src="https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&q=80&w=800&h=300" class="img-fluid rounded shadow-sm mb-3" alt="Fundamentos ISO">
            </div>
            <p class="lead">El primer pilar de un Auditor Líder es dominar a la perfección el vocabulario y la génesis de la norma, así como las primeras etapas del ciclo PDCA (Plan, Do, Check, Act) dictadas por la estructura de alto nivel (HLS).</p>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-key"></i> 1. Principios de la Seguridad de la Información</h4>
            <ul class="mb-4 text-justify list-group list-group-flush">
                <li class="list-group-item bg-transparent"><strong>Confidencialidad:</strong> Garantizar que la información sea accesible sólo para quienes estén autorizados a tener acceso. <br><em class="text-danger">» Ejemplo de brecha:</em> Un empleado envía por error el padrón de salarios a todo el personal.</li>
                <li class="list-group-item bg-transparent"><strong>Integridad:</strong> Salvaguardar la exactitud y totalidad de la información y los métodos de procesamiento. <br><em class="text-danger">» Ejemplo de brecha:</em> Un hacker altera el saldo de una cuenta bancaria o el monto de una factura.</li>
                <li class="list-group-item bg-transparent"><strong>Disponibilidad:</strong> Asegurar que los usuarios autorizados tengan acceso a la información y a los activos asociados cuando lo requieran. <br><em class="text-danger">» Ejemplo de brecha:</em> Un ataque DDoS colapsa los servidores web, impidiendo compras.</li>
                <li class="list-group-item bg-transparent"><strong>No Repudio y Trazabilidad (Atributos extendidos):</strong> Capacidad de probar que una acción fue realizada y por quién (Ej. un log inalterable, firma digital).</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-sitemap"></i> 2. La Familia ISO/IEC 27000</h4>
            <p><strong>Dato de examen:</strong> ISO 27001 es la ÚNICA norma que establece "requisitos" obligatorios (usa el verbo "debe") y, por lo tanto, es la única contra la que una empresa se puede certificar formalmente.</p>
            <ul class="mb-4 text-justify list-unstyled ml-3 border-start border-info ps-3">
                <li>🔹 <strong>ISO/IEC 27000:</strong> Terminología y glosario.</li>
                <li>🔹 <strong>ISO/IEC 27002:</strong> Código de buenas prácticas. Aporta los controles de seguridad documentados en el Anexo A de la 27001, explicando *cómo* aplicarlos. <em>Usa el verbo 'debería' (sugerencia)</em>.</li>
                <li>🔹 <strong>ISO/IEC 27003:</strong> Guía de implementación.</li>
                <li>🔹 <strong>ISO/IEC 27005:</strong> Metodología y gestión de riesgos en seguridad de la información.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-cubes"></i> 3. Despliegue de Cláusulas Normativas (4 al 7) - PDCA</h4>
            
            <h5 class="mt-3 text-secondary">Cláusula 4: Contexto de la Organización</h5>
            <p>No se puede proteger a ciegas. La organización debe definir qué ambiente habita, entender las leyes locales (4.1/4.2) y demarcar su <strong>Alcance (4.3)</strong>. <br>
            <div class="alert alert-warning border-warning"><strong>⚠️ PREGUNTA TÍPICA:</strong> El auditor debe solicitar el Alcance Documentado del SGSI antes de empezar. El Alcance define los límites físicos e informáticos (ej. "El SGSI cubre la sede Lima y los servicios cloud AWS, pero excluye a la sucursal de Bogotá"). Las exclusiones no pueden dejar por fuera riesgos críticos del negocio núcleo.</div></p>

            <h5 class="mt-3 text-secondary">Cláusula 5: Liderazgo</h5>
            <p>La Alta Dirección no puede delegar ciegamente todo en IT. Tienen la responsabilidad suprema. Deben aprobar la <strong>Política General de Seguridad de la Información (5.2)</strong>. <br>
            <em>Criterio para auditoría:</em> La política debe estar documentada, comunicada, disponible a interesados, y ser apropiada a los propósitos de la organización.</p>

            <h5 class="mt-3 text-secondary">Cláusula 6: Planificación</h5>
            <p>Contiene el motor de la ISO: La apreciación y tratamiento de riesgos (Cláusula 6.1.2 y 6.1.3). El principal entregable aquí es la <strong>Declaración de Aplicabilidad (Statement of Applicability - SoA)</strong>.<br>
            <strong>El SoA es un documento legal crítico de auditoría que lista:</strong><br>
            a) Todos los controles del Anexo A analizados.<br>
            b) Si se aplican o no en la organización.<br>
            c) La justificación de su inclusión (ej: "exigido por ley").<br>
            d) Si están implementados en la realidad.<br>
            e) La justificación imperativa de por qué cualquier control aplicable del Anexo A fue omitido.</p>

            <h5 class="mt-3 text-secondary">Cláusula 7: Soporte</h5>
            <p>Recursos, control documentario y concientización (Awareness). <strong>Para el Examen:</strong> Una caída recurrente en auditoría es la falta de evidencia de inducción o capacitaciones recurrentes a los empleados. Un sistema robusto de políticas falla si la secretaria pincha enlaces de Phishing por ignorancia. Asimismo, <strong>7.5 Información Documentada</strong> dicta reglas estrictas sobre control de versiones de políticas y quién tiene autoridad para aprobarlas.</p>
        """
    },
    "dia_2": {
        "titulo": "Día 2: Dominio de Gestión de Riesgos y Reglas de Auditoría",
        "icono": "fa-balance-scale",
        "contenido": """
            <div class="mb-4 text-center">
                <img src="https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&q=80&w=800&h=300" class="img-fluid rounded shadow-sm mb-3" alt="Riesgos y Metodología">
            </div>
            
            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-fire-extinguisher"></i> 1. Gestión Integral del Riesgo (ISO 27005)</h4>
            <p class="lead">El auditor debe evaluar minuciosamente si la matriz o metodología empleada por el cliente está generando un marco de seguridad real o solo papeleo.</p>

            <h5 class="mt-3 text-secondary">Conceptos Basales</h5>
            <ul class="text-justify mb-3">
                <li><strong>Activo:</strong> Cualquier cosa que tenga valor para la organización (Hardware, software, data, personas, reputación).</li>
                <li><strong>Amenaza:</strong> Causa potencial de un incidente no deseado que puede causar daño (Ransomware, Tormenta, Ingeniero Social).</li>
                <li><strong>Vulnerabilidad:</strong> Debilidad intrínseca que puede ser explotada (Falta de parches, puerta sin seguro físico).</li>
            </ul>

            <h5 class="mt-3 text-secondary">Fases Críticas Acordes a 6.1.2:</h5>
            <ol class="text-justify">
                <li><strong>Apreciación del Riesgo:</strong> 
                    <ul>
                        <li><span class="text-primary">Identificación:</span> Encontrar las combinaciones Activo-Amenaza-Vulnerabilidad.</li>
                        <li><span class="text-primary">Análisis:</span> Determinar consecuencias (Impacto) y probabilidad de ocurrencia. (R = P x I).</li>
                        <li><span class="text-primary">Evaluación:</span> Comparar la puntuación "R" obtenida con los <em>Criterios de Aceptación</em> aprobados por la gerencia para decidir la "prioridad" (Qué solucionamos primero).</li>
                    </ul>
                </li>
            </ol>

            <div class="alert alert-danger border-danger">
                <strong>💡 PREGUNTA OBLIGADA DE EXAMEN PECB: Opciones de Tratamiento de Riesgos</strong><br>
                Si tienes un riesgo calificado como inaceptable (Rojo), debes elegir una sola vía:<br><br>
                <strong>1. Modificar (Mitigar):</strong> Aplicar los controles de seguridad de ISO 27002 (Ej. Instalar un firewall y antivirus) para reducir probabilidad o impacto.<br>
                <strong>2. Retener (Aceptar):</strong> Tolerar el riesgo intencionalmente (Ej. Solucionarlo cuesta $1 millón, pero el impacto sería de apenas $10,000). Requiere firma estricta de la dirección.<br>
                <strong>3. Evitar:</strong> Eliminar de tajo el activo o actividad (Ej. Cancelar totalmente el uso de laptops fuera de la empresa o desconectar el servidor y tirarlo).<br>
                <strong>4. Transferir (Compartir):</strong> Outsourcing o Seguros a terceros. La gestión se comparte, la responsabilidad del SGSI jamás.
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-5"><i class="fas fa-gavel"></i> 2. Arquitectura de una Auditoría (ISO 19011)</h4>
            
            <h5 class="mt-3 text-secondary">Principios de Auditoría OBLIGATORIOS</h5>
            <p>Integridad, Presentación ecuánime (reportar lo bueno y lo malo objetivamente), Debido Cuidado Profesional (ser competente y diligente), Confidencialidad, e <strong>Independencia</strong> (El auditor debe ser imparcial. <em>Ej: No puedes auditar tu propio departamento de IT, ni certificar a una empresa que tú mismo asesoraste en los últimos 2 años</em>).</p>

            <h5 class="mt-3 text-secondary">Tipos de Auditoría (Fases y Definiciones)</h5>
            <ul class="text-justify list-unstyled ml-3 border-start border-success ps-3">
                <li>🟢 <strong>Primera Parte (Interna):</strong> Ejecutada por la misma empresa. Valida mejora interna.</li>
                <li>🔵 <strong>Segunda Parte (Proveedores):</strong> Ejecutada contra entidades externas bajo acuerdos de servicio (Ej. Auditar el Datacenter de AWS bajo tus políticas).</li>
                <li>🟣 <strong>Tercera Parte (Externa y Legal):</strong> Ejecutada por entes de Certificación (BSI, PECB, AENOR). Provee un sello válido internacionalmente sujeto a acreditación de IAF.</li>
            </ul>

            <h5 class="mt-3 text-secondary">Rol del Auditor Líder durante la Fase 1</h5>
            <p>La Fase 1 (Revisión Documental) a menudo sucede remoto. El líder lee los manuales del cliente y evalúa su madurez teórica (SoA, Alcance, Evaluación de Riesgos y Política Documntada). Busca confirmar la predisposición del SGSI. <em>Si la arquitectura de la organización es un caos o carecen de SoA, el Auditor debe cancelar, no tiene sentido viajar a hacer auditoría Fase 2 de algo que no existe en papel.</em>
        """
    },
    "dia_3": {
        "titulo": "Día 3: Ejecución de la Auditoría FASE 2 In Situ y Examen de Evidencias",
        "icono": "fa-clipboard-check",
        "contenido": """
            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-play"></i> 1. El Rigor de la Fase 2</h4>
            <p class="lead">Es la inmersión de campo. El equipo pasa días en las instalaciones del cliente, contrastando sistemáticamente si lo declarado en los documentos de la Fase 1 es lo que se respira en la realidad operativa.</p>
            
            <h5 class="mt-3 text-secondary">La Reunión de Apertura (Opening Meeting)</h5>
            <p>Hito procesal gobernado por el Auditor Líder e involucrando obligatoriamente a la Alta Dirección. <strong>El Examen exige saber qué se debe comunicar:</strong></p>
            <ul class="mb-4 text-justify list-group list-group-flush">
                <li class="list-group-item bg-transparent">Presentación del equipo auditor, guías y observadores. Confirmación estricta de Identidades y Confidencialidad.</li>
                <li class="list-group-item bg-transparent">Confirmación técnica del Plan de Auditoría (Horarios, salas a visitar, perfiles a entrevistar).</li>
                <li class="list-group-item bg-transparent">Método de Reporte: Explicación de cómo las No Conformidades serán tratadas.</li>
                <li class="list-group-item bg-transparent">Logística: Confirmación de espacios de descanso, áreas no permitidas y disponibilidad por contingencias de emergencia.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-user-secret"></i> 2. Recolección de Evidencia de Auditoría</h4>
            <div class="alert alert-secondary border-secondary mb-4">
                <strong>Limitación Estructural:</strong> Los auditores jamás pueden revisarlo "todo". Tienen un tiempo de vida y alcance limitado. Actúan bajo el concepto de <strong>MUESTREO</strong> (Seleccionando carpetas, tickets o transacciones aleatorias o estadísticas) y proyectan un porcentaje de seguridad en su veredicto.
            </div>
            
            <ol class="text-justify mb-4">
                <li><strong>Entrevistas:</strong> Deberían fluir naturalmente. El auditor hace preguntas ABIERTAS ("Cuénteme de su política de contraseñas") e induce al auditado a mostrar la ruta. Un error garrafal en examen es "El auditor interrogando como policía judicial".</li>
                <li><strong>Revisión de Registros Documentales:</strong> Búsqueda de Logs de red, Actas de bajas médicas en RRHH (para evidenciar bloqueos lógicos en Directorio Activo), tickets Jira, reportes de vulnerabilidad de un PenTest previo.</li>
                <li><strong>Observación Directa:</strong> <em>Ver para creer.</em> Comprobar físicamente (Ej. caminar detrás del administrador mientras ingresa a la sala de servidores para notar si desliza su tarjeta biométrica. Revisar escritorios buscando Post-Its con contraseñas - <em>"Clear Desk and Clear Screen Policy"</em>).</li>
            </ol>

            <h4 class="text-primary border-bottom pb-2 mt-5"><i class="fas fa-times-circle"></i> 3. La Matemática Pericial de las No Conformidades (NC)</h4>
            <p>Se produce un Hallazgo de Auditoría cuando comparamos: <strong>Evidencia Objetiva VS. Criterio de Auditoría.</strong></p>
            
            <h5 class="mt-3 text-danger">FÓRMULA PECB OBLIGATORIA PARA REDACTAR UN HALLAZGO NEGATIVO:</h5>
            <div class="p-3 mb-4 bg-light border border-dark rounded">
                <strong>(A) Criterio Infringido:</strong> "La Cláusula 6.1.3 y la política interna de Firewall v4 exige bloquear puertos Inbound de Telnet".<br><br>
                <strong>(B) Declaración de Fallo:</strong> "La organización no está implementando este bloqueo de manera unificada".<br><br>
                <strong>(C) Evidencia Objetiva Recolectada:</strong> "...esto resultó evidente durante la revisión técnica con el SysAdmin Luis el 14 de Enero, observando en la consola de Fortinet que el puerto TCP-23 se encontraba libre en la regla 144 del DataCenter Principal".
            </div>

            <p><strong>Clasificación de Severidad:</strong></p>
            <ul class="text-justify">
                <li><strong>NC MAYOR (Bloquea la Certificación):</strong> Omisión absoluta, incapacidad sistémica de un requisito o falla generalizada que pone en duda al control operacional sobre la seguridad IT. Causaría pérdida astronómica (Ej. Un banco que no encripta su base de datos principal, un equipo de IT que no atiende incidentes de grado crítico por abandono).</li>
                <li><strong>NC MENOR (Falla en la que sí te certificas):</strong> Falla aislada y parcial. El control existe pero alguien lo omitió. Un error humano aislado de índole documental que no destroza la base de protección (Ej. El departamento legal no firmó la actualización anual del anexo C de confidencialidad a tiempo por un día, el extintor de una de diez salas eléctricas estaba en revisión mensual el día anterior).</li>
                <li><strong>Oportunidad de Mejora (OdM):</strong> Recomendación técnica para optimizar procesos y prevenir un fallo inminente en el futuro usando buenas prácticas.</li>
            </ul>
        """
    },
    "dia_4": {
        "titulo": "Día 4: Compilación, Reunión de Cierre y Psicología de la Competencia",
        "icono": "fa-chess-king",
        "contenido": """
            <div class="mb-4 text-center">
                <img src="https://images.unsplash.com/photo-1556155092-490a1ba16284?auto=format&fit=crop&q=80&w=800&h=300" class="img-fluid rounded shadow-sm mb-3" alt="Reunión de Cierre">
            </div>

            <h4 class="text-primary border-bottom pb-2 mt-4"><i class="fas fa-tasks"></i> 1. Preparación de las Conclusiones</h3>
            <p class="lead">Antes del cierre masivo, el equipo de auditores se encierra en una sala. Consensúan las evidencias. Se desechan las no conformidades dudosas o que no tienen respaldo documental absoluto. Solo se llevan a la mesa defectos incuestionables.</p>

            <h5 class="mt-3 text-secondary">La Formulación de la Recomendación final</h5>
            <p>El esquema de un Organismo de Certificación dictamina que el Equipo Auditor NO certifica. Ellos <strong>recomiendan</strong>. El ente supervisor (comité IAF del organismo legal) ratificará y emitirá el certificado en base a este informe.</p>
            <ul>
                <li><strong>Recomendación positiva plena:</strong> Cero No conformidades.</li>
                <li><strong>Recomendación positiva pre-condicionada:</strong> Existen varias NC Menores. Se otorga la recomendación de "Avanzar a la Certificación SI y SOLO SI la empresa envía un plan correctivo creíble en los siguientes 30-90 días".</li>
                <li><strong>Cancelación negativa (Follow-Up / Suspensión):</strong> Existen NC Mayores. Se retiene y se requiere un <em>Follow-up Assessment</em> o nueva auditoría para constatar corrección operativa antes de pensar en el certificado.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-5"><i class="fas fa-users-cog"></i> 2. La Reunión de Cierre y Mecánica Correctiva</h3>
            <p>El Auditor Líder dirige el cierre. Una vez expuestas las evidencias y sentenciado el dictamen, pueden ocurrir desacuerdos con el CISO o Gerente general del auditado.</p>
            <div class="alert alert-info border-info mb-4 text-justify">
                <strong>ATENCIÓN (Escenario PECB de Soft-Skill):</strong> Si un Gerente General comienza a gritar enfurecido negando una No Conformidad que es evidente, el auditor líder debe mantener la calma, mostrar la evidencia documentada que sustentó el hallazgo. <em>El auditor NO retira hallazgos por presión, miedo ni negociaciones.</em> Si el cliente discrepa absolutamente, el auditor tomará nota, agregará la justificación discrepante al acta y derivará el problema al Proceso Documentado de Apelaciones Oficial que tiene su Casa Certificadora matriz.
            </div>

            <h5 class="mt-3 text-secondary">Acciones Correctivas (Cláusula 10) VS Corrección Inmediata</h5>
            <ul class="text-justify">
                <li><strong>Corrección:</strong> Solución temporal, de curita. (Ej. Viste un cable pelado en red principal, el administrador le pone cinta aislante el mismo instante frente a ti). <em>El auditor felicita, pero la No Conformidad Menor sigue en pie por existir el fallo operativo base.</em></li>
                <li><strong>Acción Correctiva de la Causa Raíz (AC):</strong> El auditado tiene días para sentarse, hacer un Diagrama de Ishikawa / 5 Por qué y entender: ¿Por qué había un cable pelado ignorado durante meses en un activo primario?. (Respuesta raíz: "El presupuesto de reparca no preveía mantenimientos proactivos en la subsección XYZ por falta de recursos asignados temporalmente"). Soluciona esto permanentemente.</li>
                <li><strong>Seguimiento de Eficacia:</strong> El auditor (o su firma matriz) debe agendar obligatoriamente una revisión presencial o documental a futuro para revisar si el PAC (Plan de Acción Correctiva) ha destruido la causa raíz o fue papeleo falso.</li>
            </ul>

            <h4 class="text-primary border-bottom pb-2 mt-5"><i class="fas fa-brain"></i> 3. La Ética y Psicología del Rol del Auditor</h3>
            <p>El comportamiento de los auditores rige si el prestigio ISO es real o una pantomima fraudulenta.</p>
            <ul class="text-justify mb-5">
                <li><strong>Conflicto de Interés Consultivo (Regla de 2 Años):</strong> Ningún auditor puede auditar una porción o la entidad total en caso exista una relación contractual (por mínima que sea) o filiación personal que comprometa su objetividad. Haber diseñado consultoría/implementación invalida por un rango oficial estricto.</li>
                <li><strong>Manejo de Obstrucciones Técnicas:</strong> Si el representante del auditado demora el plan escondiendo documentos, dando respuestas estrafalarias o evitando presentar el personal, es deber del Auditor Líder dar ultimátums escalados: 1. Dialogar con la base > 2. Escalar a la alta gerencia dictando riesgo de suspensión > 3. Suspender en efecto la auditoría por falta de cooperación generalizada dejando acta.</li>
                <li><strong>Soberanía del Informe de Auditoría:</strong> El informe pertenece inconfundiblemente al auditado. Está sellado por acuerdo legal vinculante y bajo ninguna legislación del secretismo público ISO los hallazgos deben ser reproducidos para terceros externos, salvo requerimiento judicial ineludible o de acreditador superior.</li>
            </ul>
        """
    }
}
