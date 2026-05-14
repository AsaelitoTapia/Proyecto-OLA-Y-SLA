import os
from fpdf import FPDF
from datetime import datetime

class GeneradorSIRI(FPDF):
    def __init__(self, tipo_doc, proyecto):
        super().__init__()
        self.tipo_doc = tipo_doc.upper()
        self.proyecto = proyecto
        self.set_auto_page_break(auto=True, margin=20)
        
    def header(self):
        if self.page_no() > 1:
            self.set_font("Arial", "B", 8)
            self.set_text_color(100, 100, 100)
            self.cell(95, 5, "CENTRO UNIVERSITARIO UAEMEX ATLACOMULCO", 0, 0, "L")
            self.cell(95, 5, "INGENIERIA EN COMPUTACION - ICO28", 0, 1, "R")
            self.set_font("Arial", "", 7)
            self.cell(0, 5, f"Documento: {self.tipo_doc} | SIRI V1.0", 0, 1, "R")
            self.line(10, 22, 200, 22)
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120, 120, 120)
        # Pie de página solicitado: Administracion de recurso Informaticos-ICO28
        self.cell(0, 10, "Administracion de recurso Informaticos-ICO28 | Pagina " + str(self.page_no()), 0, 0, "C")

    def titulo_seccion(self, num, titulo):
        self.ln(5)
        self.set_font("Arial", "B", 12)
        self.set_fill_color(230, 235, 245)
        self.set_text_color(0, 51, 102)
        self.cell(0, 12, f"{num}  {titulo.upper()}", ln=True, fill=True, border=1)
        self.ln(4)
        self.set_text_color(0)

    def subseccion(self, num, titulo):
        self.set_font("Arial", "B", 10)
        self.set_text_color(50, 50, 50)
        self.cell(0, 8, f"{num} {titulo}", ln=True)
        self.ln(2)
        self.set_text_color(0)

    def txt_bloque(self, texto):
        self.set_font("Arial", "", 10)
        self.multi_cell(0, 6, texto)
        self.ln(2)

def generar_entregable(tipo, depto_id=None):
    es_ola = (tipo == "OLA")
    proy_name = "Sistema Integral de Recursos Informaticos (SIRI)"
    
    integrantes = [
        "Joselyn Aguirre Alejo", "Jaquelin Olivares Hernandez",
        "Josue Guadalupe Palacios Franco", "Jose Angel Pinto Ramos", "Asael Tapia Lopez"
    ]
    
    # --- Datos Departamentales (CRM, Clientes y Métricas Detalladas) ---
    nombre_depto = ""
    crm_info = ""
    clientes_info = ""
    acciones_met = []

    if es_ola and depto_id:
        if depto_id == "1":
            nombre_depto = "Infraestructura y Redes"
            crm_info = "SIRI-Net Monitor (Nagios/SNMP) para control de nodos y tráfico."
            clientes_info = "Área de Servicios Digitales y Desarrollo Interno."
            acciones_met = [
                ["Revisión de Nodos (15 PCs)", "99.5% Uptime", "Monitoreo preventivo de cableado y switches."],
                ["Respuesta a Falla de Red", "< 15 Minutos", "Intervención técnica en Gateway IPv6."],
                ["Configuración de Router", "1 Hora", "Ajuste de tablas de ruteo y filtrado."]
            ]
        elif depto_id == "2":
            nombre_depto = "Gestion de Datos y CRM"
            crm_info = "SIRI-CRM Bibliotecario para administración de usuarios y acervo bibliográfico."
            clientes_info = "Personal Bibliotecario y Administrativo (Biblioteca Santiago Velasco Ruiz)."
            acciones_met = [
                ["Respaldo Integral DB", "Diario (00:00h)", "Snapshot de MongoDB para asegurar integridad."],
                ["Sincronización OPAC", "Real Time", "Actualización automática de catálogo digital."],
                ["Depuración de Registros", "Semanal", "Mantenimiento preventivo de tablas de préstamos."]
            ]
        elif depto_id == "3":
            nombre_depto = "Seguridad Informatica"
            crm_info = "SIRI-Secure para control de acceso, logs y protección perimetral."
            clientes_info = "Dirección del Centro Universitario y Usuarios en Sala."
            acciones_met = [
                ["Mitigación de Amenazas", "100%", "Bloqueo inmediato de IPs maliciosas y malware."],
                ["Auditoría de Logs", "Semanal", "Revisión de accesos no autorizados al servidor."],
                ["Actualización Firewall", "Diario", "Actualización de firmas de antivirus y reglas."]
            ]

    pdf = GeneradorSIRI(f"{tipo} - {nombre_depto}" if es_ola and depto_id else tipo, proy_name)
    
    # --- P1: PORTADA ---
    pdf.add_page()
    pdf.ln(30)
    pdf.set_font("Arial", "B", 24)
    pdf.multi_cell(0, 12, f"ACUERDO DE NIVELES\n{'OPERACIONALES' if es_ola else 'DE SERVICIO'}", align="C")
    if es_ola and nombre_depto:
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, f"DEPARTAMENTO: {nombre_depto}", ln=True, align="C")
    pdf.ln(10)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"PROYECTO: {proy_name}", ln=True, align="C")
    pdf.ln(10)
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 7, "Entidad: Estado de Mexico\nUniversidad: Centro Universitario UAEMex Atlacomulco\nBiblioteca: Profesor Santiago Velasco Ruiz", align="C")
    pdf.ln(15)
    pdf.set_font("Arial", "B", 10)
    pdf.cell(0, 7, "EQUIPO RESPONSABLE:", ln=True, align="C")
    pdf.set_font("Arial", "", 10)
    for p in integrantes: pdf.cell(0, 6, p, ln=True, align="C")
    pdf.ln(20)
    pdf.set_font("Arial", "B", 10)
    pdf.cell(0, 10, f"FECHA DE EMISION: {datetime.now().strftime('%d/%m/%Y')}", ln=True, align="C")
    
    if os.path.exists("logo.png"):
        pdf.image("logo.png", x=160, y=250, w=35)

    # --- P2: INDICE ---
    pdf.add_page()
    pdf.titulo_seccion("1", "Indice de Contenido")
    indice = [
        "2 OBJETIVO DEL DOCUMENTO", "3 ABREVIATURAS Y DEFINICIONES TÉCNICAS", 
        "4 REFERENCIAS NORMATIVAS Y LEGALES", "5 DESCRIPCIÓN DEL NIVEL OPERACIONAL", 
        "  5.1 OBJETIVOS GENERALES DEL SERVICIO SIRI", "  5.2 VALOR E IMPACTO ORGANIZACIONAL", 
        "6 EQUIPO DE TRABAJO E INVOLUCRADOS", "  6.1 INFRAESTRUCTURA, REDES Y HARDWARE", 
        "  6.2 DESARROLLO DE SOFTWARE Y GESTIÓN DE DATOS", "7 MATRIZ DE NIVELES Y TIEMPOS", 
        "  7.1 MÉTRICAS DE DISPONIBILIDAD Y RENDIMIENTO", "8 PROTOCOLOS DE ESCALAMIENTO Y CONTINUIDAD", 
        "  8.1 MATRIZ DE IMPACTO Y PRIORIZACIÓN", "9 MECANISMOS DE AUDITORÍA Y MONITOREO", 
        "10 CONTROL DE VERSIONES Y FIRMAS"
    ]
    for item in indice:
        pdf.set_font("Arial", "", 10)
        pdf.cell(0, 8, item, border="B", ln=True)

    # --- P3: OBJETIVOS Y DEFINICIONES ---
    pdf.add_page()
    if es_ola and crm_info:
        pdf.titulo_seccion("1.1", "Identificacion Departamental del OLA")
        pdf.txt_bloque(f"CRM / Software Identificado: {crm_info}")
        pdf.txt_bloque(f"Clientes del Departamento: {clientes_info}")

    pdf.titulo_seccion("2", "Objetivo del Documento")
    if es_ola:
        pdf.txt_bloque("Este documento de Nivel Operacional (OLA) define el marco de cooperacion tecnica interna para el proyecto SIRI. Asegura que el equipo responsable mantenga la infraestructura de red, la seguridad informatica y la base de datos en niveles optimos.")
    else:
        pdf.txt_bloque("El presente Acuerdo de Nivel de Servicio (SLA) constituye el compromiso formal de la Unidad de TIC frente a la Biblioteca. Define las garantias de disponibilidad del catalogo digital y la velocidad de navegacion en los equipos de computo.")

    pdf.titulo_seccion("3", "Abreviaturas y Definiciones")
    pdf.set_font("Arial", "B", 9)
    pdf.cell(45, 8, "CONCEPTO", 1, 0, "C", True); pdf.cell(145, 8, "DEFINICIÓN TÉCNICA", 1, 1, "C", True)
    pdf.set_font("Arial", "", 8)
    conceptos = [
        ["IPv6 GATEWAY", "Configuracion de red implementada por Josue para el ruteo avanzado de paquetes."],
        ["CLUSTER MONGODB", "Base de datos gestionada por Jaquelin para la persistencia del SIRI."],
        ["API SIRI", "Interfaz de Joselyn para la gestion de prestamos y devoluciones."],
        ["FIREWALL", "Proteccion perimetral configurada por Jose Angel para los 15 equipos."],
        ["WLAN", "Red inalambrica instalada por Asael para soporte de dispositivos moviles."],
        ["SIRI-CRM", "Herramienta de gestion de clientes y recursos para la Biblioteca Santiago Velasco Ruiz."]
    ]
    for c in conceptos:
        pdf.cell(45, 8, c[0], 1); pdf.cell(145, 8, c[1], 1, ln=True)

    # --- P4: REFERENCIAS ---
    pdf.add_page()
    pdf.titulo_seccion("4", "Referencias Normativas y Legales")
    pdf.txt_bloque("1. Estandares de Ingenieria en Computacion - Centro Universitario UAEMex Atlacomulco.")
    pdf.txt_bloque("2. Norma ISO/IEC 20000 para la Gestion de Servicios de TI.")
    pdf.txt_bloque("3. Manual de Identidad UAEMex y reglamentos de la Biblioteca Santiago Velasco Ruiz.")
    pdf.txt_bloque("4. Guia Tecnica MAAGTICSI para la administracion de proyectos bibliotecarios.")

    pdf.titulo_seccion("5", "Descripcion del Nivel")
    pdf.subseccion("5.1", "Objetivos Generales del Servicio SIRI")
    pdf.txt_bloque("Modernizar la Biblioteca mediante el reemplazo de registros manuales por un sistema digital. Se habilitara un area de computo con 15 terminales para consulta OPAC e investigacion academica.")

    # --- P5: INVOLUCRADOS ---
    pdf.add_page()
    pdf.titulo_seccion("6", "Equipo Responsable e Involucrados")
    pdf.subseccion("6.1", "Infraestructura, Redes y Hardware")
    pdf.set_font("Arial", "B", 8)
    headers = ["Ingeniero", "Cargo", "Funciones Criticas", "Nivel"]
    w_cols = [50, 45, 65, 30]
    for i, h in enumerate(headers): pdf.cell(w_cols[i], 10, h, 1, 0, "C", True)
    pdf.ln()
    pdf.set_font("Arial", "", 8)
    infra_data = [
        ["Josue G. Palacios Franco", "Arquitecto Lead", "Gestion de Servidor y Red IPv6", "L3"],
        ["Asael Tapia Lopez", "Network Admin", "Conectividad Fisica y Wi-Fi", "L2"],
        ["Jose Angel Pinto Ramos", "Security Manager", "Firewall y Antivirus Corporativo", "L2"]
    ]
    for r in infra_data:
        for i, v in enumerate(r): pdf.cell(w_cols[i], 8, v, 1)
        pdf.ln()

    # --- P6: DESARROLLO ---
    pdf.add_page()
    pdf.subseccion("6.2", "Desarrollo de Software y Gestion de Datos")
    pdf.set_font("Arial", "B", 8)
    for i, h in enumerate(headers): pdf.cell(w_cols[i], 10, h, 1, 0, "C", True)
    pdf.ln()
    pdf.set_font("Arial", "", 8)
    data_dev = [
        ["Joselyn Aguirre Alejo", "Backend Dev", "Logica de Negocio y Reportes", "L2"],
        ["Jaquelin Olivares Hernandez", "DBA Specialist", "Respaldos y Salud de MongoDB", "L2"]
    ]
    for r in data_dev:
        for i, v in enumerate(r): pdf.cell(w_cols[i], 8, v, 1)
        pdf.ln()

    
    pdf.titulo_seccion("7", "Matriz de Niveles y Tiempos")
    if es_ola and acciones_met:
        pdf.subseccion("7.1", "Acciones Tecnicas y Metricas de Cumplimiento de Tiempo")
        t_heads = ["Accion Tecnica", "Meta / Tiempo", "Descripcion de Accion"]
        tw = [60, 40, 90]
        pdf.set_font("Arial", "B", 8)
        for i, h in enumerate(t_heads): pdf.cell(tw[i], 10, h, 1, 0, "C", True)
        pdf.ln()
        pdf.set_font("Arial", "", 8)
        for r in acciones_met:
            for i, v in enumerate(r): pdf.cell(tw[i], 8, v, 1)
            pdf.ln()
    else:
        pdf.subseccion("7.1", "Garantias para el Usuario (SLA)")
        t_heads = ["Servicio", "Disponibilidad", "Penalizacion"]
        for h in t_heads: pdf.cell(63.3, 10, h, 1, 0, "C", True)
        pdf.ln()
        pdf.set_font("Arial", "", 8)
        t_data = [["Acceso Catalogo", "99.9%", "Auditoria Tecnica"], ["Wi-Fi Publico", "95.0%", "Soporte Extra"]]
        for r in t_data:
            for v in r: pdf.cell(63.3, 8, v, 1)
            pdf.ln()

    
    pdf.add_page()
    pdf.titulo_seccion("8", "Protocolos de Escalamiento")
    pdf.subseccion("8.1", "Matriz de Priorizacion")
    pdf.set_font("Arial", "B", 9)
    pdf.cell(40, 10, "Impacto/Urg.", 1, 0, "C", True); pdf.cell(50, 10, "Alta", 1, 0, "C", True); pdf.cell(50, 10, "Media", 1, 0, "C", True); pdf.cell(50, 10, "Baja", 1, 1, "C", True)
    pdf.set_font("Arial", "", 9)
    prio_matrix = [["Total", "P1 (1 H)", "P2 (3 H)", "P3 (6 H)"], ["Parcial", "P2 (3 H)", "P3 (6 H)", "P4 (12 H)"]]
    for fila in prio_matrix:
        for i, val in enumerate(fila): pdf.cell(40 if i==0 else 50, 10, val, 1)
        pdf.ln()

    pdf.titulo_seccion("9", "Mecanismos de Monitoreo")
    pdf.txt_bloque("Monitoreo tecnico de latencia de red y logs de transacciones en base de datos NoSQL.")

    pdf.titulo_seccion("10", "Control de Versiones y Firmas")
    for h in ["Vers.", "Cambio", "Fecha", "Autor"]: pdf.cell([15, 110, 30, 35][["Vers.", "Cambio", "Fecha", "Autor"].index(h)], 10, h, 1, 0, "C", True)
    pdf.ln()
    pdf.cell(15, 8, "1.0", 1); pdf.cell(110, 8, f"Documento {tipo} SIRI - Final ICO28", 1); pdf.cell(30, 8, "11/05/26", 1); pdf.cell(35, 8, "Josue P.", 1)

    nombre_pdf = f"{tipo}_{nombre_depto.replace(' ','_')}_BIBLIOTECA.pdf"
    pdf.output(nombre_pdf)
    print(f"\n[SISTEMA] Documento '{nombre_pdf}' generado con exito.")

# --- INTERFAZ ---
while True:
    print("\n" + "="*65)
    print("  SISTEMA DE GOBERNANZA SIRI - UAEMEX ATLACOMULCO")
    print("  ADMINISTRACION DE RECURSOS INFORMATICOS - ICO28")
    print("="*65)
    print("  [1] Generar OLA: Infraestructura y Redes")
    print("  [2] Generar OLA: Gestion de Datos y CRM")
    print("  [3] Generar OLA: Seguridad Informatica")
    print("  [4] Generar SLA")
    print("  [5] SALIR DEL PROGRAMA")
    print("-"*65)
    
    opc = input("\n  Selecciona la accion (1-5): ").strip()
    
    if opc in ["1", "2", "3"]:
        generar_entregable(tipo="OLA", depto_id=opc)
    elif opc == "4":
        generar_entregable(tipo="SLA")
    elif opc in ["5", "salir", "SALIR"]:
        print("\nCerrando sistema... Documentos realizados exitosamente")
        break
    else:
        print("\nError: Opcion no valida.")