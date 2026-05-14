from jinja2 import Template
import weasyprint
from datetime import datetime
import os
import pandas as pd

def generate_pdf_report(dataframe, summary, output_filename="report.pdf", title="Automated Report"):
    """
    Generate professional PDF report with charts
    """
    os.makedirs(os.path.dirname(output_filename), exist_ok=True)
    
    html_template = """
    <html>
    <head>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }
            h1 { color: #2c3e50; text-align: center; }
            h2 { color: #34495e; border-bottom: 2px solid #eee; padding-bottom: 10px; }
            table { width: 100%; border-collapse: collapse; margin: 20px 0; }
            th, td { border: 1px solid #ddd; padding: 10px; text-align: left; }
            th { background-color: #f8f9fa; }
            img { max-width: 100%; height: auto; display: block; margin: 20px auto; border: 1px solid #ddd; }
            .header { text-align: center; margin-bottom: 40px; }
            .footer { text-align: center; margin-top: 50px; color: #7f8c8d; font-size: 0.9em; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>{{ title }}</h1>
            <p><strong>Generated on:</strong> {{ date }}</p>
        </div>
        
        <h2>Data Summary</h2>
        <p><strong>Total Rows:</strong> {{ summary.total_rows }} | 
           <strong>Total Columns:</strong> {{ summary.total_columns }}</p>
        
        <h2>Data Preview</h2>
        {{ table|safe }}
        
        <h2>Visualizations</h2>
        {% if charts %}
            {% for chart in charts %}
                <img src="{{ chart }}" alt="Chart"/>
            {% endfor %}
        {% endif %}
        
        <div class="footer">
            Automated Report Generator • {{ date }}
        </div>
    </body>
    </html>
    """
    
    template = Template(html_template)
    table_html = dataframe.head(10).to_html(index=False, classes="table")
    
    html_content = template.render(
        title=title,
        date=datetime.now().strftime("%B %d, %Y at %H:%M"),
        summary=summary,
        table=table_html,
        charts=[]   # Will add charts later
    )
    
    weasyprint.HTML(string=html_content).write_pdf(output_filename)
    print(f"✅ PDF Report successfully generated: {output_filename}")
