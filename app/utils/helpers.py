from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import os
from datetime import datetime

class PDFGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.create_custom_styles()
    
    def create_custom_styles(self):
        """Crea estilos personalizados para el PDF"""
        self.styles.add(ParagraphStyle(
            name='Title',
            parent=self.styles['Heading1'],
            fontSize=24,
            alignment=1,
            spaceAfter=30
        ))
        
        self.styles.add(ParagraphStyle(
            name='Subtitle',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.darkblue,
            spaceAfter=10
        ))
        
        self.styles.add(ParagraphStyle(
            name='TurnTitle',
            parent=self.styles['Heading3'],
            fontSize=12,
            textColor=colors.darkgreen,
            spaceAfter=5
        ))
    
    def generate_daily_report(self, data):
        """Genera un reporte PDF del día"""
        # Crear nombre de archivo
        fecha = data['fecha'].replace('-', '_')
        filename = f"pdfs/reporte_{fecha}.pdf"
        
        # Crear documento
        doc = SimpleDocTemplate(
            filename,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=72
        )
        
        story = []
        
        # Título
        title = Paragraph(f"Reporte de Trabajo - {data['fecha']}", self.styles['Title'])
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Resumen por turnos
        for turno_nombre, turno_data in [
            ('Mañana', data['mañana']),
            ('Tarde', data['tarde']),
            ('Noche', data['noche'])
        ]:
            turno_title = Paragraph(f"Turno: {turno_nombre}", self.styles['TurnTitle'])
            story.append(turno_title)
            
            # Trabajadores
            if turno_data['trabajadores']:
                trabajadores_text = f"<b>Trabajadores:</b> {', '.join(turno_data['trabajadores'])}"
                story.append(Paragraph(trabajadores_text, self.styles['Normal']))
            
            # Actividades
            if turno_data['actividades']:
                actividades_text = f"<b>Actividades:</b>"
                story.append(Paragraph(actividades_text, self.styles['Normal']))
                
                for actividad in turno_data['actividades']:
                    story.append(Paragraph(f"• {actividad}", self.styles['Normal'], leftIndent=20))
            
            # Observaciones
            if turno_data['observaciones']:
                obs_text = f"<b>Observaciones:</b> {turno_data['observaciones']}"
                story.append(Paragraph(obs_text, self.styles['Normal']))
            
            story.append(Spacer(1, 15))
        
        # Pie de página
        story.append(Spacer(1, 30))
        fecha_gen = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        pie = Paragraph(f"Generado el: {fecha_gen}", self.styles['Normal'])
        story.append(pie)
        
        # Construir PDF
        doc.build(story)
        return filename
    