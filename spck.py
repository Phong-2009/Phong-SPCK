import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# 1. Khởi tạo App
app = dash.Dash(__name__)

# --- CHUẨN BỊ DỮ LIỆU TỪ TẤT CẢ CÁC BIỂU ĐỒ ---

# Biểu đồ xu hướng (Line Chart) - Bổ sung Khu vực khác
df_trend = pd.DataFrame({
    "Năm": [1980, 1985, 1990, 1995, 2000, 2005, 2008, 2012, 2016, 2020],
    "Toàn Cầu": [20, 50, 80, 100, 210, 480, 680, 360, 50, 0],
    "Bắc Mỹ": [10, 30, 45, 50, 100, 250, 350, 155, 20, 0],
    "Châu Âu": [2, 5, 10, 15, 60, 130, 190, 120, 15, 0],
    "Nhật Bản": [5, 15, 20, 30, 40, 60, 65, 50, 10, 0],
    "Khu vực khác": [1, 2, 5, 8, 15, 45, 80, 40, 5, 0]
})

# Doanh thu theo khu vực (Pie Chart)
df_region_pie = pd.DataFrame({
    "Khu vực": ["Bắc Mỹ", "Châu Âu", "Nhật Bản", "Khác"],
    "Phần trăm": [49.3, 27.3, 14.5, 8.9]
})

# Doanh thu theo thể loại (Bar Chart)
df_genre_val = pd.DataFrame({
    "Thể loại": ["Action", "Sports", "Shooter", "Role-Playing", "Platform", "Misc", "Racing", "Fighting", "Simulation", "Puzzle", "Adventure", "Strategy"],
    "Doanh thu": [1750, 1330, 1050, 930, 820, 800, 730, 450, 400, 250, 240, 180]
})

# Tỷ lệ thể loại (Pie Chart)
df_genre_pie = pd.DataFrame({
    "Thể loại": ["Action", "Sports", "Shooter", "Role-Playing", "Khác"],
    "Tỷ lệ %": [19.6, 14.9, 11.6, 8.9, 45.0]
})

# Thị phần Top 5 Publisher (Donut Chart)
df_pub = pd.DataFrame({
    "Publisher": ["Nintendo", "Electronic Arts", "Activision", "Sony", "Ubisoft"],
    "Thị phần": [38.0, 23.6, 15.5, 12.9, 10.1]
})

# --- TẠO CÁC BIỂU ĐỒ TƯƠNG TÁC ---
fig_trend = px.line(df_trend, x="Năm", y=["Toàn Cầu", "Bắc Mỹ", "Châu Âu", "Nhật Bản", "Khu vực khác"], 
                   title="📈 Xu Hướng Doanh Thu Toàn Cầu & Khu Vực", markers=True)

fig_genre_bar = px.bar(df_genre_val, x="Doanh thu", y="Thể loại", orientation='h',
                      title="🎮 Doanh Thu Chi Tiết Theo Thể Loại (Triệu USD)", color="Doanh thu")

fig_region_pie = px.pie(df_region_pie, values="Phần trăm", names="Khu vực", 
                       title="🌍 Thị Phần Doanh Thu Khu Vực", hole=0.3)

fig_genre_pie = px.pie(df_genre_pie, values="Tỷ lệ %", names="Thể loại", 
                      title="📊 Tỷ Trọng Thể Loại Game", color_discrete_sequence=px.colors.qualitative.Pastel)

fig_pub_donut = px.pie(df_pub, values="Thị phần", names="Publisher", 
                      title="🏆 Top 5 Nhà Xuất Bản", hole=0.5)

# --- GIAO DIỆN DASHBOARD ---
app.layout = html.Div(style={'backgroundColor': '#f0f2f5', 'padding': '20px', 'fontFamily': 'Arial'}, children=[
    html.H1("HỆ THỐNG DASHBOARD PHÂN TÍCH GAME TOÀN DIỆN", style={'textAlign': 'center', 'color': '#1f2937'}),

    # Hàng 1: Biểu đồ xu hướng
    html.Div([dcc.Graph(figure=fig_trend)], style={'padding': '10px', 'backgroundColor': 'white', 'borderRadius': '10px'}),

    # Hàng 2: Doanh thu Thể loại và Tỷ lệ Thể loại
    html.Div([
        html.Div([dcc.Graph(figure=fig_genre_bar)], style={'width': '60%', 'display': 'inline-block'}),
        html.Div([dcc.Graph(figure=fig_genre_pie)], style={'width': '38%', 'display': 'inline-block', 'marginLeft': '2%'})
    ], style={'marginTop': '20px', 'display': 'flex'}),

    # Hàng 3: Khu vực và Nhà xuất bản
    html.Div([
        html.Div([dcc.Graph(figure=fig_region_pie)], style={'width': '49%', 'display': 'inline-block'}),
        html.Div([dcc.Graph(figure=fig_pub_donut)], style={'width': '49%', 'display': 'inline-block', 'marginLeft': '2%'})
    ], style={'marginTop': '20px', 'display': 'flex'})
])

if __name__ == '__main__':
    app.run(debug=True)