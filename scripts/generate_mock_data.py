"""
Generate a mock product catalog PDF for testing the RAG system.
This PDF contains intentionally high prices to demonstrate the agent's ability
to detect non-competitive pricing.
"""

import sys
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))
from config.config import DATA_DIR

def generate_catalog():
    """Generate the NeoStats Spring Catalog PDF with trap items."""
    
    # Ensure data directory exists
    DATA_DIR.mkdir(exist_ok=True)
    
    # Output file path
    output_path = DATA_DIR / "NeoStats_Spring_Catalog.pdf"
    
    # Create PDF
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18
    )
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#666666'),
        spaceAfter=20,
        alignment=1
    )
    
    # Add title
    title = Paragraph("NeoStats Spring 2024 Product Catalog", title_style)
    elements.append(title)
    
    subtitle = Paragraph("Premium Electronics & Accessories", subtitle_style)
    elements.append(subtitle)
    elements.append(Spacer(1, 0.3 * inch))
    
    # Product data with "trap" items (intentionally high prices)
    data = [
        ['Product Name', 'SKU', 'Category', 'Price', 'Stock'],
        ['Sony WH-1000XM5 Headphones', 'SONY-WH1000XM5', 'Audio', '$450.00', 'In Stock'],
        ['Logitech MX Master 3S Mouse', 'LOG-MXMASTER3S', 'Peripherals', '$130.00', 'In Stock'],
        ['Samsung T7 Shield 2TB SSD', 'SAM-T7-2TB', 'Storage', '$200.00', 'In Stock'],
        ['Apple AirPods Pro (2nd Gen)', 'APPLE-AIRPODS-PRO2', 'Audio', '$249.00', 'In Stock'],
        ['Logitech C920 Webcam', 'LOG-C920', 'Peripherals', '$79.99', 'In Stock'],
        ['SanDisk Extreme 1TB SSD', 'SANDISK-EXT-1TB', 'Storage', '$149.99', 'In Stock'],
        ['Razer DeathAdder V3 Mouse', 'RAZER-DA-V3', 'Gaming', '$69.99', 'In Stock'],
        ['Blue Yeti Microphone', 'BLUE-YETI-BLK', 'Audio', '$129.99', 'In Stock'],
        ['Anker PowerCore 20000mAh', 'ANKER-PC-20K', 'Power', '$49.99', 'In Stock'],
        ['TP-Link Archer AX3000 Router', 'TPL-AX3000', 'Networking', '$149.99', 'In Stock'],
    ]
    
    # Create table
    table = Table(data, colWidths=[2.5*inch, 1.5*inch, 1*inch, 0.8*inch, 0.8*inch])
    
    # Add style to table
    table.setStyle(TableStyle([
        # Header row
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Data rows
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        
        # Highlight trap items (rows 1-3: Sony, Logitech, Samsung)
        ('TEXTCOLOR', (3, 1), (3, 3), colors.HexColor('#c0392b')),  # Red price for trap items
        ('FONTNAME', (3, 1), (3, 3), 'Helvetica-Bold'),
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 0.5 * inch))
    
    # Add footer note
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.HexColor('#999999'),
        alignment=1
    )
    
    footer = Paragraph(
        "NeoStats Electronics | Spring 2024 | Prices subject to change | All items ship within 2-3 business days",
        footer_style
    )
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    
    print(f"✅ Successfully generated catalog: {output_path}")
    print(f"\n📊 Catalog contains {len(data)-1} products")
    print("\n⚠️  TRAP ITEMS (Intentionally High Prices):")
    print("   1. Sony WH-1000XM5 Headphones - $450.00 (Market: ~$348)")
    print("   2. Logitech MX Master 3S Mouse - $130.00 (Market: ~$99)")
    print("   3. Samsung T7 Shield 2TB SSD - $200.00 (Market: ~$160)")
    print("\nThese items are priced above market to test the agent's competitive analysis.\n")

if __name__ == "__main__":
    generate_catalog()
