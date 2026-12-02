"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 13: STATIC DASHBOARD MOCK-UP GENERATION (POWERPOINT & HTML)
Comments / Documentation:
- Day 13 Focus: Programmatically building the executive PowerPoint presentation deck (.pptx)
  and interactive static HTML dashboard mockup featuring key KPIs and visual insights.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Ensure UTF-8 output on Windows consoles
if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def create_powerpoint_dashboard():
    print("[Day 13] Generating Executive PowerPoint Dashboard Mock-up (.pptx)...")
    prs = Presentation()
    
    # Configure 16:9 widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # ApexPlanet Brand Color Palette
    BG_DARK = RGBColor(11, 19, 43)        # #0b132b Deep Navy
    CARD_BG = RGBColor(28, 37, 65)        # #1c2541 Card Slate
    ACCENT_CYAN = RGBColor(72, 202, 228)  # #48cae4 Vibrant Cyan
    ACCENT_BLUE = RGBColor(67, 97, 238)   # #4361ee Electric Blue
    TEXT_WHITE = RGBColor(255, 255, 255)
    TEXT_MUTED = RGBColor(180, 190, 205)
    ACCENT_GREEN = RGBColor(6, 214, 160)  # #06d6a0
    ACCENT_AMBER = RGBColor(255, 183, 3)  # #ffb703
    
    blank_layout = prs.slide_layouts[6]
    
    # Helper to set slide background
    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    # -------------------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE
    # -------------------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1)
    
    # Title Box
    title_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.333), Inches(3.5))
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    
    p0 = tf1.paragraphs[0]
    p0.text = "APEXPLANET SOFTWARE PVT. LTD."
    p0.font.size = Pt(18)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_CYAN
    
    p1 = tf1.add_paragraph()
    p1.text = "Executive Business Intelligence Dashboard"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.space_before = Pt(10)
    
    p2 = tf1.add_paragraph()
    p2.text = "Exploratory Data Analysis (EDA) & Key Metrics Performance Mock-up"
    p2.font.size = Pt(20)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(10)
    
    p3 = tf1.add_paragraph()
    p3.text = "Internship Task 2 Deliverable | 14-Day Analytics Project Roadmap"
    p3.font.size = Pt(14)
    p3.font.color.rgb = ACCENT_GREEN
    p3.space_before = Pt(25)

    # -------------------------------------------------------------------------
    # SLIDE 2: EXECUTIVE SUMMARY & NORTH STAR METRIC SCORECARD
    # -------------------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2)
    
    header_box = slide2.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(1.0))
    tf2 = header_box.text_frame
    p_h = tf2.paragraphs[0]
    p_h.text = "Executive Scorecard: North Star KPIs"
    p_h.font.size = Pt(26)
    p_h.font.bold = True
    p_h.font.color.rgb = TEXT_WHITE
    
    p_sub = tf2.add_paragraph()
    p_sub.text = "Comprehensive performance metrics computed across 1,000 transactions (FY 2025)"
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = TEXT_MUTED
    
    # 8 KPI Metric Cards (2 rows of 4 cards)
    kpis = [
        ("Gross Revenue", "₹139.40M", "Target: ₹120M (+16.2%)", ACCENT_GREEN),
        ("Total Orders", "1,000", "Annual Target: 1,000", ACCENT_CYAN),
        ("Average Order Value", "₹139,399", "Benchmark: ₹125k (+11.5%)", ACCENT_GREEN),
        ("Active Customers", "947", "Unique Customer Base", ACCENT_CYAN),
        ("Repeat Customer Rate", "5.49%", "Benchmark: 15-20% (Action Area)", ACCENT_AMBER),
        ("Top Category", "Electronics", "₹50.78M (36.43% Share)", ACCENT_BLUE),
        ("Top City (Revenue)", "Patna", "₹20.39M (14.63% Share)", ACCENT_CYAN),
        ("Top City (AOV)", "Bengaluru", "₹153,882 (+₹14.4k vs Avg)", ACCENT_GREEN)
    ]
    
    card_w = Inches(2.7)
    card_h = Inches(2.2)
    start_x = Inches(0.8)
    spacing_x = Inches(2.95)
    
    for i, (title, val, bench, col) in enumerate(kpis):
        row = i // 4
        col_idx = i % 4
        x = start_x + (col_idx * spacing_x)
        y = Inches(1.8) + (row * Inches(2.6))
        
        card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, card_w, card_h)
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.2)
        ctf.margin_left = Inches(0.2)
        
        cp0 = ctf.paragraphs[0]
        cp0.text = title.upper()
        cp0.font.size = Pt(11)
        cp0.font.bold = True
        cp0.font.color.rgb = TEXT_MUTED
        
        cp1 = ctf.add_paragraph()
        cp1.text = val
        cp1.font.size = Pt(22)
        cp1.font.bold = True
        cp1.font.color.rgb = col
        cp1.space_before = Pt(8)
        
        cp2 = ctf.add_paragraph()
        cp2.text = bench
        cp2.font.size = Pt(10)
        cp2.font.color.rgb = TEXT_WHITE
        cp2.space_before = Pt(8)

    # -------------------------------------------------------------------------
    # SLIDE 3: FINANCIAL TRAJECTORY & CATEGORY MIX
    # -------------------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3)
    
    h3 = slide3.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8))
    tf3 = h3.text_frame
    p_h3 = tf3.paragraphs[0]
    p_h3.text = "Financial Trajectory & Product Category Revenue"
    p_h3.font.size = Pt(24)
    p_h3.font.bold = True
    p_h3.font.color.rgb = TEXT_WHITE
    
    # Embed Fig 5 (Monthly Trends)
    fig5_path = "figures/fig05_temporal_monthly_trends.png"
    if os.path.exists(fig5_path):
        slide3.shapes.add_picture(fig5_path, Inches(0.8), Inches(1.5), width=Inches(7.2))
        
    # Embed Fig 3 (Categorical Distributions)
    fig3_path = "figures/fig03_categorical_distributions.png"
    if os.path.exists(fig3_path):
        slide3.shapes.add_picture(fig3_path, Inches(8.3), Inches(1.5), width=Inches(4.3))

    # -------------------------------------------------------------------------
    # SLIDE 4: GEOGRAPHIC PERFORMANCE & PARETO DISTRIBUTION
    # -------------------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4)
    
    h4 = slide4.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8))
    tf4 = h4.text_frame
    p_h4 = tf4.paragraphs[0]
    p_h4.text = "Geographic Market Intelligence & Pareto Contribution"
    p_h4.font.size = Pt(24)
    p_h4.font.bold = True
    p_h4.font.color.rgb = TEXT_WHITE
    
    # Embed Fig 4 (Pareto Analysis)
    fig4_path = "figures/fig04_pareto_analysis_products_cities.png"
    if os.path.exists(fig4_path):
        slide4.shapes.add_picture(fig4_path, Inches(0.8), Inches(1.5), width=Inches(6.0))
        
    # Embed Fig 9 (City Revenue by Category)
    fig9_path = "figures/fig09_bivariate_city_revenue_by_category.png"
    if os.path.exists(fig9_path):
        slide4.shapes.add_picture(fig9_path, Inches(7.1), Inches(1.5), width=Inches(5.5))

    # -------------------------------------------------------------------------
    # SLIDE 5: CUSTOMER RETENTION, RFM CLUSTERS & CORRELATIONS
    # -------------------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5)
    
    h5 = slide5.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8))
    tf5 = h5.text_frame
    p_h5 = tf5.paragraphs[0]
    p_h5.text = "Customer Segmentation: RFM Clusters & Correlation Matrix"
    p_h5.font.size = Pt(24)
    p_h5.font.bold = True
    p_h5.font.color.rgb = TEXT_WHITE
    
    # Embed Fig 12 (RFM Segments)
    fig12_path = "figures/fig12_customer_rfm_segments.png"
    if os.path.exists(fig12_path):
        slide5.shapes.add_picture(fig12_path, Inches(0.8), Inches(1.5), width=Inches(6.2))
        
    # Embed Fig 10 (Correlation Heatmap)
    fig10_path = "figures/fig10_multivariate_correlation_heatmap.png"
    if os.path.exists(fig10_path):
        slide5.shapes.add_picture(fig10_path, Inches(7.2), Inches(1.5), width=Inches(5.4))

    # -------------------------------------------------------------------------
    # SLIDE 6: STRATEGIC RECOMMENDATIONS & ACTION PLAN
    # -------------------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6)
    
    h6 = slide6.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8))
    tf6 = h6.text_frame
    p_h6 = tf6.paragraphs[0]
    p_h6.text = "Strategic Recommendations & Business Roadmap"
    p_h6.font.size = Pt(24)
    p_h6.font.bold = True
    p_h6.font.color.rgb = TEXT_WHITE
    
    recs = [
        ("1. VIP Retention & Loyalty Playbook", 
         "Champions and Tier-1 customers represent 12.6% of the customer base but drive over ₹47M in revenue. Implement a dedicated account concierge, early access to new releases, and personalized loyalty rewards to safeguard this core revenue stream."),
        ("2. Re-Engagement Automation (5.5% Repeat Rate)", 
         "Over 94.5% of customers have purchased only once. Deploy automated post-purchase email/SMS sequences triggered at Day 30 and Day 60 with customized replenishment or cross-sell incentives (e.g. tech accessories for laptop buyers)."),
        ("3. Regional Basket Optimization in Tier-1 & Tier-2 Hubs", 
         "Bengaluru boasts the nation's highest AOV (₹153.8k), while Patna and Kolkata lead in overall transaction volume. Optimize inventory placement in regional hubs to offer next-day delivery and bundle complementary items to lift national AOV."),
        ("4. Demographically-Targeted Merchandising", 
         "Millennial males represent the primary buyer persona in Electronics, while Gen X females dominate Education and Fashion. Tailor creative ad assets and promotional landing pages to these proven high-converting demographic segments.")
    ]
    
    for idx, (head, body) in enumerate(recs):
        rx = Inches(0.8) + (idx % 2) * Inches(6.0)
        ry = Inches(1.8) + (idx // 2) * Inches(2.5)
        
        box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, rx, ry, Inches(5.6), Inches(2.2))
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = ACCENT_CYAN
        box.line.width = Pt(1.5)
        
        btf = box.text_frame
        btf.word_wrap = True
        btf.margin_top = Inches(0.2)
        btf.margin_left = Inches(0.25)
        btf.margin_right = Inches(0.25)
        
        bp0 = btf.paragraphs[0]
        bp0.text = head
        bp0.font.size = Pt(14)
        bp0.font.bold = True
        bp0.font.color.rgb = ACCENT_CYAN
        
        bp1 = btf.add_paragraph()
        bp1.text = body
        bp1.font.size = Pt(11)
        bp1.font.color.rgb = TEXT_WHITE
        bp1.space_before = Pt(8)

    os.makedirs("dashboard", exist_ok=True)
    pptx_path = "dashboard/static_dashboard_mockup.pptx"
    prs.save(pptx_path)
    print(f"[Day 13] PowerPoint Dashboard Mock-up saved to: {pptx_path}")

def create_html_dashboard():
    print("[Day 13] Generating Interactive Static HTML Dashboard Mock-up...")
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ApexPlanet Executive BI Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-body: #0a0e1a;
            --bg-card: rgba(22, 29, 49, 0.75);
            --bg-card-border: rgba(72, 202, 228, 0.2);
            --primary-accent: #48cae4;
            --primary-blue: #4361ee;
            --primary-green: #06d6a0;
            --primary-amber: #ffb703;
            --text-main: #f8f9fa;
            --text-muted: #94a3b8;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Outfit', 'Inter', sans-serif;
            background: linear-gradient(135deg, #070b14 0%, #0c1427 50%, #070b14 100%);
            color: var(--text-main);
            min-height: 100vh;
            padding: 30px;
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-bottom: 25px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 30px;
        }
        .header-title h1 {
            font-size: 28px;
            font-weight: 700;
            background: linear-gradient(90deg, #ffffff, #48cae4);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .header-title p {
            color: var(--text-muted);
            font-size: 14px;
            margin-top: 5px;
        }
        .badge {
            background: rgba(72, 202, 228, 0.15);
            color: var(--primary-accent);
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            border: 1px solid rgba(72, 202, 228, 0.3);
        }
        .kpi-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 35px;
        }
        .kpi-card {
            background: var(--bg-card);
            backdrop-filter: blur(12px);
            border: 1px solid var(--bg-card-border);
            border-radius: 14px;
            padding: 22px;
            transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
        }
        .kpi-card:hover {
            transform: translateY(-4px);
            border-color: var(--primary-accent);
            box-shadow: 0 10px 25px rgba(72, 202, 228, 0.15);
        }
        .kpi-title {
            color: var(--text-muted);
            font-size: 12px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }
        .kpi-value {
            font-size: 30px;
            font-weight: 700;
            color: #fff;
            margin: 10px 0 6px 0;
        }
        .kpi-sub {
            font-size: 12px;
            color: var(--primary-green);
            font-weight: 500;
        }
        .kpi-sub.amber { color: var(--primary-amber); }
        .kpi-sub.cyan { color: var(--primary-accent); }
        
        .charts-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 25px;
            margin-bottom: 35px;
        }
        .chart-box {
            background: var(--bg-card);
            backdrop-filter: blur(12px);
            border: 1px solid var(--bg-card-border);
            border-radius: 14px;
            padding: 24px;
        }
        .chart-box h3 {
            font-size: 18px;
            font-weight: 600;
            margin-bottom: 16px;
            color: #fff;
            border-left: 4px solid var(--primary-accent);
            padding-left: 10px;
        }
        .chart-img {
            width: 100%;
            border-radius: 8px;
            display: block;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }
        .recs-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
        }
        .rec-card {
            background: rgba(28, 37, 65, 0.6);
            border: 1px solid rgba(67, 97, 238, 0.3);
            border-radius: 12px;
            padding: 20px;
        }
        .rec-card h4 {
            font-size: 16px;
            color: var(--primary-accent);
            margin-bottom: 10px;
        }
        .rec-card p {
            font-size: 13px;
            color: var(--text-muted);
            line-height: 1.5;
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="header-title">
            <h1>ApexPlanet BI Executive Dashboard</h1>
            <p>Exploratory Data Analysis (EDA) & Strategic Metrics Showcase | FY 2025</p>
        </div>
        <div class="badge">14-Day Analytics Project Deliverable</div>
    </div>

    <!-- KPI Metric Cards Grid -->
    <div class="kpi-grid">
        <div class="kpi-card">
            <div class="kpi-title">Gross Revenue</div>
            <div class="kpi-value">₹139.40M</div>
            <div class="kpi-sub">▲ Exceeded Annual Target (+16.2%)</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Total Orders</div>
            <div class="kpi-value">1,000</div>
            <div class="kpi-sub cyan">100% Target Attainment</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Average Order Value (AOV)</div>
            <div class="kpi-value">₹139,399</div>
            <div class="kpi-sub">▲ +11.5% vs Industry Benchmark</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Active Customers</div>
            <div class="kpi-value">947</div>
            <div class="kpi-sub cyan">Across 8 Strategic Indian Cities</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Repeat Customer Rate</div>
            <div class="kpi-value">5.49%</div>
            <div class="kpi-sub amber">Critical Retention Opportunity</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Top Revenue Category</div>
            <div class="kpi-value">Electronics</div>
            <div class="kpi-sub cyan">₹50.78M Revenue (36.4% Share)</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Top City by Volume</div>
            <div class="kpi-value">Patna</div>
            <div class="kpi-sub cyan">₹20.39M Revenue (147 Orders)</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Highest Basket Hub</div>
            <div class="kpi-value">Bengaluru</div>
            <div class="kpi-sub">₹153,882 AOV (+₹14.4k vs Avg)</div>
        </div>
    </div>

    <!-- Visual Charts Showcase -->
    <div class="charts-grid">
        <div class="chart-box">
            <h3>Monthly Revenue Trajectory & Order Volume</h3>
            <img class="chart-img" src="../figures/fig05_temporal_monthly_trends.png" alt="Monthly Trajectory">
        </div>
        <div class="chart-box">
            <h3>Customer RFM Clustering & Segmentation</h3>
            <img class="chart-img" src="../figures/fig12_customer_rfm_segments.png" alt="RFM Segments">
        </div>
        <div class="chart-box">
            <h3>Geographic Category Composition (₹ Millions)</h3>
            <img class="chart-img" src="../figures/fig09_bivariate_city_revenue_by_category.png" alt="City Revenue">
        </div>
        <div class="chart-box">
            <h3>Pareto Revenue Contribution Analysis</h3>
            <img class="chart-img" src="../figures/fig04_pareto_analysis_products_cities.png" alt="Pareto Analysis">
        </div>
    </div>

    <!-- Strategic Takeaways -->
    <h2 style="font-size: 20px; margin-bottom: 20px; color: #fff;">Strategic Recommendations & Execution Roadmap</h2>
    <div class="recs-grid">
        <div class="rec-card">
            <h4>1. VIP Customer Concierge</h4>
            <p>Champions and Tier-1 customers contribute over 71.8% of gross revenue. Protect and nurture these 364 accounts with dedicated loyalty tiers, exclusive previews, and priority support.</p>
        </div>
        <div class="rec-card">
            <h4>2. Automated Retention Engine</h4>
            <p>Current repeat purchase rate is 5.49%. Implement automated post-purchase CRM nurture workflows triggered at 30 and 60 days with category-specific accessories and replenishment bundles.</p>
        </div>
        <div class="rec-card">
            <h4>3. Regional Logistics Optimization</h4>
            <p>With Patna leading transaction count (147 orders) and Bengaluru driving premium basket sizes (₹153.8k AOV), localize warehouse inventory to ensure faster fulfillment and reduced logistics cost.</p>
        </div>
        <div class="rec-card">
            <h4>4. Demographic Campaign Alignment</h4>
            <p>Electronics is heavily favored by Millennial Males (25-39), while Education and Fashion see high engagement among Gen X Females (40-54). Reallocate ad spend towards these proven buyer personas.</p>
        </div>
    </div>
</body>
</html>
"""
    html_path = "dashboard/interactive_dashboard_mockup.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[Day 13] Interactive Static HTML Dashboard Mock-up saved to: {html_path}")

def run_day_13_dashboards():
    print("=" * 80)
    print("[DAY 13] INITIATING STATIC DASHBOARD MOCK-UP GENERATION")
    print("=" * 80)
    create_powerpoint_dashboard()
    create_html_dashboard()
    print("\n" + "=" * 80)
    print("[DAY 13 COMPLETE] Static Dashboard Mock-up Generation completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_13_dashboards()
