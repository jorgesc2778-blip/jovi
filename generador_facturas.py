import flet as ft
from fpdf import FPDF
import datetime
import random
import os

# --- CLASE PRINCIPAL DEL PDF (DISEÑO PREMIUM CON LOGO MAXI) ---
class DocumentoTaller(FPDF):
    def __init__(self, tipo_doc):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_margins(15, 15, 15)
        self.set_auto_page_break(auto=True, margin=20)
        self.tipo_doc = tipo_doc 

    def header(self):
        # 1. CONTROL DEL LOGO REDIMENSIONADO (MÁS GRANDE Y PROPORCIONAL)
        logo_path = os.path.join(os.getcwd(), 'logo.png')
        
        if os.path.exists(logo_path):
            try:
                # Se aumenta el ancho a 75mm para que luzca imponente el aerógrafo arcoíris
                self.image(logo_path, 15, 10, 75)
            except Exception as e:
                print(f"Error cargando imagen: {e}")
                self.set_font('Helvetica', 'B', 22)
                self.set_text_color(11, 44, 91)
                self.cell(110, 6, 'PAINCAR', ln=1)
        else:
            self.set_font('Helvetica', 'B', 24)
            self.set_text_color(11, 44, 91) 
            self.cell(110, 6, 'PAINCAR', ln=1)

        # 2. BLOQUE DERECHO: CUADRO DE NUMERACIÓN TIPO DIAN
        self.set_text_color(0, 0, 0)
        self.set_font('Helvetica', 'B', 9)
        self.rect(125, 10, 70, 26) # Cuadro superior derecho fijo
        self.set_xy(125, 12)
        self.cell(70, 4, self.tipo_doc, ln=1, align='C')
        
        self.set_x(125)
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(217, 119, 6) # Color naranja corporativo
        
        num_doc = "FE-001" if self.tipo_doc == "FACTURA ELECTRÓNICA DE VENTA" else "COT-001"
        self.cell(70, 6, f'No. {num_doc}', ln=1, align='C')
        
        self.set_x(125)
        self.set_font('Helvetica', '', 7)
        self.set_text_color(100, 116, 139)
        if self.tipo_doc == "FACTURA ELECTRÓNICA DE VENTA":
            self.cell(70, 3, 'Habilitación DIAN según Resolución', ln=1, align='C')
            self.set_x(125)
            self.cell(70, 3, 'No. 18760000001 de 2026/01/01', ln=1, align='C')
            self.set_x(125)
            self.cell(70, 3, 'Rango Autorizado: FE-1 al FE-1000', ln=1, align='C')
        else:
            self.cell(70, 3, 'Documento Informativo / No válido como factura', ln=1, align='C')
            self.set_x(125)
            self.cell(70, 3, 'Vigencia de la oferta: 15 días calendario', ln=1, align='C')

        # 3. DATOS DE PAINCAR AUTOMOTRIZ (Ubicados de forma elegante al lado derecho del logo grande)
        self.set_xy(95, 38) # Posición X calculada para que no toque la colita del arcoíris
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(30, 41, 59)
        self.cell(100, 4, 'PAINCAR - Acabados Automotrices Profesionales', ln=1)
        
        self.set_font('Helvetica', '', 8.5)
        self.set_text_color(71, 85, 105)
        self.set_x(95)
        self.cell(100, 3.8, 'NIT: 83.235.251', ln=1)
        self.set_x(95)
        self.cell(100, 3.8, 'Régimen Simplificado / No Responsable de IVA', ln=1)
        self.set_x(95)
        self.cell(100, 3.8, 'Dirección: Calle 13 # 7-35 Palermo - Huila, Colombia', ln=1)
        self.set_x(95)
        self.cell(100, 3.8, 'Celular: +57 317 237 4787 | jyoval1798@gmail.com', ln=1)
        
        # Bajamos el cursor lo suficiente para empezar el bloque del cliente sin colisiones
        self.set_xy(15, 62)

    def footer(self):
        self.set_y(-30)
        self.line(15, self.get_y(), 195, self.get_y())
        self.ln(2)
        self.set_font('Helvetica', 'I', 7)
        self.set_text_color(100, 116, 139)
        
        if self.tipo_doc == "FACTURA ELECTRÓNICA DE VENTA":
            self.cell(0, 3, 'Esta es una representación gráfica de una factura electrónica de venta, generada de acuerdo a la normativa vigente.', ln=1, align='C')
            cufe_fake = "".join(random.choices("0123456789abcdef", k=40))
            self.cell(0, 4, f'CUFE: {cufe_fake}', ln=1, align='C')
        else:
            self.cell(0, 3, 'Este documento es una cotización comercial previa y no representa un compromiso de cobro coactivo.', ln=1, align='C')
            self.cell(0, 4, 'Gracias por cotizar con PAINCAR. Calidad y cumplimiento en acabados automotrices.', ln=1, align='C')
            
        self.set_font('Helvetica', '', 8)
        self.cell(0, 5, f'Página {self.page_no()}', align='C')


# --- FUNCIÓN LÓGICA PARA GENERAR EL ARCHIVO PDF ---
def generar_documento_pdf(tipo_doc, c_nombre, c_nit, c_celular, c_correo, c_direccion, lista_items):
    pdf = DocumentoTaller(tipo_doc)
    pdf.add_page()
    
    # --- BLOQUE: DATOS DEL CLIENTE ---
    pdf.set_fill_color(241, 245, 249)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(30, 41, 59)
    pdf.cell(180, 5, ' DATOS DEL ADQUIRENTE (CLIENTE)', border='TLR', ln=1, fill=True)
    
    pdf.set_font('Helvetica', '', 9)
    pdf.cell(100, 5, f' Razón Social / Nombre: {c_nombre}', border='L')
    pdf.cell(80, 5, f' Fecha de Emisión: {datetime.date.today().strftime("%d/%m/%Y")}', border='R', ln=1)
    
    pdf.cell(100, 5, f' NIT / CC: {c_nit}', border='L')
    pdf.cell(80, 5, f' Celular / Teléfono: {c_celular}', border='R', ln=1)
    
    pdf.cell(100, 5, f' Correo: {c_correo}', border='L')
    pdf.cell(80, 5, ' Forma de Pago: Contado', border='R', ln=1)
    
    pdf.cell(100, 5, f' Dirección: {c_direccion}', border='BL')
    pdf.cell(80, 5, ' Medio de Pago: Transferencia / Efectivo', border='BR', ln=1)
    
    pdf.ln(6)
    
    # --- TABLA DE PRODUCTOS / TRABAJOS ---
    pdf.set_fill_color(30, 41, 59) 
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('Helvetica', 'B', 9)
    
    pdf.cell(15, 7, 'Cant.', border=1, align='C', fill=True)
    pdf.cell(105, 7, 'Descripción del Trabajo / Repuesto / Servicio', border=1, fill=True)
    pdf.cell(30, 7, 'Precio Unit.', border=1, align='C', fill=True)
    pdf.cell(30, 7, 'Valor Total', border=1, align='C', fill=True)
    pdf.ln()
    
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Helvetica', '', 9)
    
    total_factura = 0.0
    
    for item in lista_items:
        cant = item['cantidad']
        desc = item['descripcion']
        unit = item['precio_unit']
        sub_total_item = cant * unit
        total_factura += sub_total_item
        
        pdf.cell(15, 8, f'{int(cant)}', border=1, align='C')
        pdf.cell(105, 8, f' {desc}', border=1)
        pdf.cell(30, 8, f'${unit:,.0f}', border=1, align='R')
        pdf.cell(30, 8, f'${sub_total_item:,.0f}', border=1, align='R', ln=1)
    
    lineas_relleno = max(1, 5 - len(lista_items))
    for _ in range(lineas_relleno):
        pdf.cell(15, 6, '', border=1)
        pdf.cell(105, 6, '', border=1)
        pdf.cell(30, 6, '', border=1)
        pdf.cell(30, 6, '', border=1, ln=1)
        
    # --- BLOQUE DE TOTALES ---
    subtotal_general = total_factura / 1.19
    iva_general = total_factura - subtotal_general

    pdf.ln(2)
    pdf.cell(120)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.cell(30, 6, ' Subtotal:', border=1)
    pdf.set_font('Helvetica', '', 9)
    pdf.cell(30, 6, f'${subtotal_general:,.0f}', border=1, align='R', ln=1)
    
    pdf.cell(120)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.cell(30, 6, ' IVA (19%):', border=1)
    pdf.set_font('Helvetica', '', 9)
    pdf.cell(30, 6, f'${iva_general:,.0f}', border=1, align='R', ln=1)
    
    pdf.cell(120)
    pdf.set_fill_color(241, 245, 249)
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(30, 6, ' TOTAL NETO:', border=1, fill=True)
    pdf.cell(30, 6, f'${total_factura:,.0f}', border=1, align='R', fill=True, ln=1)
    
    prefijo = "Factura" if tipo_doc == "FACTURA ELECTRÓNICA DE VENTA" else "Cotizacion"
    nombre_clean = c_nombre.replace(' ', '_')
    nombre_archivo = f"{prefijo}_{nombre_clean}.pdf"
    pdf.output(nombre_archivo)
    return nombre_archivo


# --- INTERFAZ GRÁFICA CON FLET ---
def main(page: ft.Page):
    page.title = "Sistema de Control PAINCAR"
    page.window_width = 580
    page.window_height = 850
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = "adaptive"

    items_agregados = []

    titulo = ft.Text("PAINCAR - Gestión de Trabajos", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900)
    
    dropdown_tipo = ft.Dropdown(
        label="Tipo de Documento", width=450,
        options=[ft.dropdown.Option("FACTURA ELECTRÓNICA DE VENTA"), ft.dropdown.Option("COTIZACIÓN")],
        value="FACTURA ELECTRÓNICA DE VENTA"
    )
    
    txt_nombre = ft.TextField(label="Nombre / Razón Social del Cliente", width=450, prefix_icon=ft.Icons.PERSON)
    txt_nit = ft.TextField(label="NIT o Cédula", width=450, prefix_icon=ft.Icons.BADGE)
    txt_celular = ft.TextField(label="Número de Contacto", width=450, prefix_icon=ft.Icons.PHONE)
    txt_correo = ft.TextField(label="Correo Electrónico", width=450, prefix_icon=ft.Icons.EMAIL)
    txt_direccion = ft.TextField(label="Dirección de Domicilio", width=450, prefix_icon=ft.Icons.HOME)
    
    txt_cantidad = ft.TextField(label="Cant.", width=80, value="1", prefix_icon=ft.Icons.NUMBERS)
    txt_desc = ft.TextField(label="Descripción del trabajo / servicio / repuesto", width=350, prefix_icon=ft.Icons.HANDYMAN)
    txt_precio_unit = ft.TextField(label="Precio Unitario ($)", width=450, prefix_icon=ft.Icons.ATTACH_MONEY)
    
    lista_visual_items = ft.ListView(expand=1, spacing=5, padding=10, height=120, width=450)
    lbl_resultado = ft.Text("", color=ft.Colors.GREEN_800, weight=ft.FontWeight.BOLD)

    def btn_añadir_click(e):
        if not txt_desc.value or not txt_precio_unit.value:
            lbl_resultado.value = "Asigna una descripción y precio antes de añadir el trabajo."
            lbl_resultado.color = ft.Colors.RED_700
            page.update()
            return
        
        try:
            cant = float(txt_cantidad.value)
            precio = float(txt_precio_unit.value)
            
            items_agregados.append({
                "cantidad": cant,
                "descripcion": txt_desc.value,
                "precio_unit": precio
            })
            
            lista_visual_items.controls.append(
                ft.Text(f"• ({int(cant)}) {txt_desc.value} - Unit: ${precio:,.0f}", size=13, color=ft.Colors.BLUE_GREY_800)
            )
            
            txt_desc.value = ""
            txt_precio_unit.value = ""
            txt_cantidad.value = "1"
            lbl_resultado.value = "¡Ítem añadido con éxito!"
            lbl_resultado.color = ft.Colors.BLUE_700
            
        except ValueError:
            lbl_resultado.value = "Cantidad o Precio inválidos. Ingresa solo números numéricos."
            lbl_resultado.color = ft.Colors.RED_700
            
        page.update()

    def btn_emitir_click(e):
        if not txt_nombre.value or not txt_nit.value:
            lbl_resultado.value = "Faltan datos obligatorios del Cliente (Nombre y NIT)."
            lbl_resultado.color = ft.Colors.RED_700
            page.update()
            return
            
        if len(items_agregados) == 0:
            lbl_resultado.value = "La lista está vacía. Añade al menos una pintura o soldadura."
            lbl_resultado.color = ft.Colors.RED_700
            page.update()
            return
        
        try:
            archivo = generar_documento_pdf(
                dropdown_tipo.value,
                txt_nombre.value,
                txt_nit.value,
                txt_celular.value if txt_celular.value else "No registrado",
                txt_correo.value if txt_correo.value else "No registrado",
                txt_direccion.value if txt_direccion.value else "Palermo, Huila",
                items_agregados
            )
            
            lbl_resultado.value = f"¡{dropdown_tipo.value} procesada!\nGuardada como: {archivo}"
            lbl_resultado.color = ft.Colors.GREEN_700
            
            txt_nombre.value = ""
            txt_nit.value = ""
            txt_celular.value = ""
            txt_correo.value = ""
            txt_direccion.value = ""
            items_agregados.clear()
            lista_visual_items.controls.clear()
            
        except Exception as ex:
            lbl_resultado.value = f"Error general: {str(ex)}"
            lbl_resultado.color = ft.Colors.RED_700
            
        page.update()

    btn_añadir = ft.ElevatedButton(
        content=ft.Text("Añadir este Ítem", weight=ft.FontWeight.BOLD),
        icon=ft.Icons.ADD_CIRCLE, 
        on_click=btn_añadir_click, 
        width=220
    )
    
    btn_emitir = ft.FilledButton(
        content=ft.Text("Emitir Factura / Cotización Completa", weight=ft.FontWeight.BOLD, size=14),
        icon=ft.Icons.PICTURE_AS_PDF, 
        on_click=btn_emitir_click, 
        width=380,
        style=ft.ButtonStyle(color=ft.Colors.WHITE, bgcolor=ft.Colors.BLUE_900)
    )

    page.add(
        ft.Column(
            [
                titulo,
                ft.Divider(height=5, color=ft.Colors.TRANSPARENT),
                dropdown_tipo,
                ft.Divider(height=5, color=ft.Colors.GREY_300),
                ft.Text("Información de Registro del Cliente", size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_700),
                txt_nombre, txt_nit, txt_celular, txt_correo, txt_direccion,
                ft.Divider(height=5, color=ft.Colors.GREY_300),
                ft.Text("Ingreso de Trabajos o Servicios (Uno a uno)", size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_700),
                ft.Row([txt_cantidad, txt_desc], alignment=ft.MainAxisAlignment.CENTER, width=450),
                txt_precio_unit,
                ft.Divider(height=5, color=ft.Colors.TRANSPARENT),
                btn_añadir,
                ft.Text("Lista de Trabajos Listos para Facturar:", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_700),
                lista_visual_items,
                ft.Divider(height=5, color=ft.Colors.GREY_300),
                btn_emitir,
                ft.Divider(height=5, color=ft.Colors.TRANSPARENT),
                lbl_resultado
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(target=main)