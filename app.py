import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# 1. 空間の定義（ノイズを排したUI設定）
st.set_page_config(page_title="Network Node Traversal", layout="centered")
st.title("編み目上の経路探索（Network Traversal）")
st.markdown("直線の移動は許されません。必ず「線」をなぞり、「交点」で意思決定を行ってください。")

# 2. ハニカム構造ネットワークの構築（状態を保持して高速化）
@st.cache_data
def build_graph():
    # グラフ理論に基づき、六角形格子（ハニカム）をノードとエッジとして生成
    G = nx.hexagonal_lattice_graph(4, 4)
    pos = nx.get_node_attributes(G, 'pos')
    
    # 中央付近のノードを絶対的な「スタート地点」として特定
    center_node = min(pos.keys(), key=lambda k: (pos[k][0]-1.5)**2 + (pos[k][1]-2.5)**2)
    return G, pos, center_node

G, pos, start_node = build_graph()

# 3. 観測者（生徒）からの介入（ターゲット指定）
st.sidebar.header("目標地点の座標設定")
st.sidebar.markdown("空間上の仮想ターゲットを動かすと、最も近い交点がゴールとして設定されます。")
target_x = st.sidebar.slider("Target X", 0.0, 3.5, 2.5, 0.1)
target_y = st.sidebar.slider("Target Y", 0.0, 5.0, 4.5, 0.1)

# 指定座標に最も近い交点（ノード）を探索し、ゴールに設定
target_node = min(pos.keys(), key=lambda k: (pos[k][0]-target_x)**2 + (pos[k][1]-target_y)**2)

# 4. 最適解の抽出（幅優先探索ベースの最短経路アルゴリズム）
try:
    path = nx.shortest_path(G, source=start_node, target=target_node)
    steps = len(path) - 1
except nx.NetworkXNoPath:
    path = []
    steps = 0

# 5. 描画プロセスの構築（LIVE感の視覚化）
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect('equal')
ax.axis('off') # 軸や枠線というノイズを完全排除

# ① 全体の網目（エッジ）を無機質なグレーで描画
nx.draw_networkx_edges(G, pos, ax=ax, edge_color="lightgray", width=1.5)
# ② すべての交点（ノード）を極小のドットとして配置
nx.draw_networkx_nodes(G, pos, ax=ax, node_size=10, node_color="gray")

# ③ 確定した経路（軌跡）のエモーショナルなハイライト
if path:
    path_edges = list(zip(path, path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax, edge_color="cyan", width=4.0)
    nx.draw_networkx_nodes(G, pos, nodelist=path, ax=ax, node_size=40, node_color="cyan")

# ④ 起点と終点の強調
nx.draw_networkx_nodes(G, pos, nodelist=[start_node], ax=ax, node_size=120, node_color="red", label="Start")
nx.draw_networkx_nodes(G, pos, nodelist=[target_node], ax=ax, node_size=120, node_color="blue", label="Goal")

st.pyplot(fig)

# 6. 生徒への教育的還元（思考の誘発）
st.markdown(f"### 経由した交点の数: **{steps} ステップ**")
st.info("💡 **思考実験:** システムが提示したのは、数ある最短経路のうちの『最初の1つ』に過ぎません。同じステップ数で到達できる別ルート（迂回ルート）が盤面上にいくつ存在するか、目で追って検証してください。")