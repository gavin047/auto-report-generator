import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# Set style
plt.style.use('seaborn-v0_8')

def save_bar_chart(df, x_col, y_col, title, filename="bar_chart.png"):
    """Create and save bar chart"""
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x=x_col, y=y_col)
    plt.title(title, fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    os.makedirs("outputs/charts", exist_ok=True)
    filepath = os.path.join("outputs/charts", filename)
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    plt.close()
    return filepath


def save_line_chart(df, x_col, y_col, title, filename="line_chart.png"):
    """Create and save line chart"""
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df, x=x_col, y=y_col, marker='o')
    plt.title(title, fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    os.makedirs("outputs/charts", exist_ok=True)
    filepath = os.path.join("outputs/charts", filename)
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    plt.close()
    return filepath


def save_pie_chart(df, value_col, label_col, title, filename="pie_chart.png"):
    """Create and save pie chart"""
    plt.figure(figsize=(8, 8))
    plt.pie(df[value_col], labels=df[label_col], autopct='%1.1f%%', startangle=90)
    plt.title(title, fontsize=14)
    plt.axis('equal')
    
    os.makedirs("outputs/charts", exist_ok=True)
    filepath = os.path.join("outputs/charts", filename)
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    plt.close()
    return filepath
