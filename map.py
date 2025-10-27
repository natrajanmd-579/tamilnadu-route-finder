import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import heapq
from collections import deque
import base64
import requests

# --------------------------
# Set Page Configuration
# --------------------------
st.set_page_config(
    page_title="Tamil Nadu District Route Finder",
    layout="wide",
    page_icon="🧭"
)

# --------------------------
# Background Image from URL
# --------------------------
def add_bg_from_url(image_url):
    response = requests.get(image_url)
    if response.status_code == 200:
        encoded_string = base64.b64encode(response.content).decode()
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:image/png;base64,{encoded_string}");
                background-size: cover;
                background-attachment: fixed;
                background-position: center;
                background-repeat: no-repeat;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    else:
        st.error("❌ Failed to load background image. Please check the URL.")

image_url = "https://wallpaperaccess.com/full/2273827.jpg"
add_bg_from_url(image_url)

# --------------------------
# Custom CSS Styling
# --------------------------
st.markdown("""
<style>
.title {
    font-size: 50px;
    text-align: center;
    color: #ffffff;
    font-weight: 900;
    text-shadow: 2px 2px 4px #000000;
    margin-top: 10px;
}
.subtitle {
    text-align: center;
    font-size: 20px;
    color: #E5E5E5;
    font-weight: 400;
    margin-bottom: 25px;
}
.stButton>button {
    background: linear-gradient(90deg, #2563eb, #1e40af);
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    font-weight: 600;
    transition: 0.4s;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #1d4ed8, #3b82f6);
    transform: scale(1.03);
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --------------------------
# Title
# --------------------------
st.markdown('<p class="title">🧭 Tamil Nadu District Route Finder</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Explore routes between Tamil Nadu districts using Uninformed & Informed Search Algorithms</p>', unsafe_allow_html=True)

# --------------------------
# Graph Data
# --------------------------
graph_data = {
    'Chennai Central': ['Arakkonam', 'Tambaram', 'Chengalpattu'],
    'Tambaram': ['Chennai Central', 'Chengalpattu', 'Villupuram'],
    'Chengalpattu': ['Tambaram', 'Chennai Central', 'Villupuram', 'Tindivanam'],
    'Villupuram': ['Chengalpattu', 'Tindivanam', 'Tiruchirappalli', 'Cuddalore', 'Ariyalur'],
    'Tindivanam': ['Chengalpattu', 'Villupuram'],
    'Cuddalore': ['Villupuram', 'Chidambaram', 'Mayiladuthurai'],
    'Chidambaram': ['Cuddalore', 'Mayiladuthurai', 'Sirkazhi'],
    'Mayiladuthurai': ['Chidambaram', 'Sirkazhi', 'Kumbakonam'],
    'Sirkazhi': ['Chidambaram', 'Mayiladuthurai'],
    'Kumbakonam': ['Mayiladuthurai', 'Thanjavur'],
    'Thanjavur': ['Kumbakonam', 'Tiruchirappalli', 'Thiruvarur', 'Pudukkottai'],
    'Thiruvarur': ['Thanjavur', 'Nagapattinam'],
    'Nagapattinam': ['Thiruvarur', 'Velankanni'],
    'Velankanni': ['Nagapattinam'],
    'Tiruchirappalli': ['Thanjavur', 'Villupuram', 'Karur', 'Dindigul', 'Ariyalur', 'Perambalur'],
    'Ariyalur': ['Tiruchirappalli', 'Villupuram', 'Perambalur'],
    'Perambalur': ['Tiruchirappalli', 'Ariyalur'],
    'Pudukkottai': ['Thanjavur', 'Karaikudi'],
    'Karaikudi': ['Pudukkottai', 'Manamadurai'],
    'Manamadurai': ['Karaikudi', 'Sivaganga'],
    'Sivaganga': ['Manamadurai', 'Madurai'],
    'Karur': ['Tiruchirappalli', 'Erode'],
    'Erode': ['Karur', 'Salem', 'Coimbatore'],
    'Salem': ['Erode', 'Jolarpettai', 'Namakkal', 'Tiruppur'],
    'Namakkal': ['Salem'],
    'Jolarpettai': ['Salem', 'Katpadi', 'Vellore'],
    'Katpadi': ['Jolarpettai', 'Vellore', 'Arakkonam'],
    'Vellore': ['Katpadi', 'Jolarpettai'],
    'Arakkonam': ['Katpadi', 'Chennai Central'],
    'Dindigul': ['Tiruchirappalli', 'Madurai'],
    'Madurai': ['Dindigul', 'Virudhunagar', 'Sivaganga'],
    'Virudhunagar': ['Madurai', 'Tirunelveli', 'Sivakasi'],
    'Sivakasi': ['Virudhunagar', 'Rajapalayam'],
    'Rajapalayam': ['Sivakasi', 'Tenkasi'],
    'Tenkasi': ['Rajapalayam', 'Tirunelveli'],
    'Tirunelveli': ['Virudhunagar', 'Nagercoil', 'Thoothukudi', 'Tenkasi'],
    'Nagercoil': ['Tirunelveli', 'Kanyakumari'],
    'Kanyakumari': ['Nagercoil'],
    'Thoothukudi': ['Tirunelveli'],
    'Coimbatore': ['Erode', 'Tiruppur'],
    'Tiruppur': ['Coimbatore', 'Salem']
}

graph_weighted = {node: {n: 1 for n in neighbors} for node, neighbors in graph_data.items()}

# --------------------------
# Algorithms
# --------------------------
def bfs(graph, start, end):
    visited, queue = set(), deque([[start]])
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == end: return path
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                queue.append(path + [neighbor])
    return []

def dfs(graph, start, end):
    visited, stack = set(), [[start]]
    while stack:
        path = stack.pop()
        node = path[-1]
        if node == end: return path
        if node not in visited:
            visited.add(node)
            for neighbor in reversed(graph[node]):
                stack.append(path + [neighbor])
    return []

def depth_limited_search(graph, start, end, limit):
    def recursive_dls(node, path, depth):
        if node == end: return path
        if depth == limit: return None
        for neighbor in graph[node]:
            if neighbor not in path:
                result = recursive_dls(neighbor, path + [neighbor], depth + 1)
                if result: return result
        return None
    return recursive_dls(start, [start], 0)

def iterative_deepening_search(graph, start, end, max_depth=10):
    for depth in range(max_depth):
        result = depth_limited_search(graph, start, end, depth)
        if result: return result
    return []

def ucs(graph, start, end):
    pq, visited = [(0, [start])], set()
    while pq:
        cost, path = heapq.heappop(pq)
        node = path[-1]
        if node == end: return path
        if node not in visited:
            visited.add(node)
            for neighbor, w in graph[node].items():
                heapq.heappush(pq, (cost + w, path + [neighbor]))
    return []

def heuristic(a, b):  # simple heuristic (can improve)
    return abs(len(a) - len(b))

def greedy_best_first(graph, start, end):
    pq, visited = [(heuristic(start, end), [start])], set()
    while pq:
        _, path = heapq.heappop(pq)
        node = path[-1]
        if node == end: return path
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                heapq.heappush(pq, (heuristic(neighbor, end), path + [neighbor]))
    return []

def astar(graph, start, end):
    pq, visited = [(heuristic(start, end), 0, [start])], set()
    while pq:
        f, g, path = heapq.heappop(pq)
        node = path[-1]
        if node == end: return path
        if node not in visited:
            visited.add(node)
            for neighbor, w in graph[node].items():
                g2 = g + w
                f2 = g2 + heuristic(neighbor, end)
                heapq.heappush(pq, (f2, g2, path + [neighbor]))
    return []

def ao_star_placeholder(graph, start, end):
    # Simplified placeholder – full AO* requires AND-OR graph structure
    st.info("ℹ️ AO* (AND-OR Search) placeholder — logic not implemented in simple graph form.")
    return bfs(graph, start, end)

# --------------------------
# Draw Graph
# --------------------------
def draw_graph(graph, path=None):
    G = nx.Graph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(18, 12))
    nx.draw(G, pos, with_labels=True, node_color="#E0E7FF", edge_color="gray", node_size=900, font_size=8, font_weight="bold")
    if path:
        nx.draw_networkx_edges(G, pos, edgelist=list(zip(path, path[1:])), edge_color="#EF4444", width=3)
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="#FACC15", node_size=1000)
    st.pyplot(plt.gcf())

# --------------------------
# Sidebar UI
# --------------------------
with st.sidebar:
    st.image("https://www.mapsofindia.com/maps/tamilnadu/tamilnadu-map.jpg", use_container_width=True)
    st.markdown("### 🧠 Algorithm Type")
    algo_type = st.radio("Select Search Category", ["Uninformed Search", "Informed Search"])

    if algo_type == "Uninformed Search":
        algo = st.selectbox("Choose Algorithm", ["BFS", "DFS", "UCS", "Depth-Limited", "Iterative Deepening"])
    else:
        algo = st.selectbox("Choose Algorithm", ["Greedy Best-First", "A*", "AO*"])

    source = st.selectbox("🏙️ Source District", sorted(graph_data.keys()))
    destination = st.selectbox("🎯 Destination District", sorted(graph_data.keys()))

# --------------------------
# Button Action
# --------------------------
if st.button("🚀 Find Route"):
    if source == destination:
        st.warning("⚠️ Source and destination are the same!")
    else:
        if algo == "BFS":
            path = bfs(graph_data, source, destination)
        elif algo == "DFS":
            path = dfs(graph_data, source, destination)
        elif algo == "Depth-Limited":
            path = depth_limited_search(graph_data, source, destination, limit=5)
        elif algo == "Iterative Deepening":
            path = iterative_deepening_search(graph_data, source, destination)
        elif algo == "UCS":
            path = ucs(graph_weighted, source, destination)
        elif algo == "Greedy Best-First":
            path = greedy_best_first(graph_data, source, destination)
        elif algo == "A*":
            path = astar(graph_weighted, source, destination)
        elif algo == "AO*":
            path = ao_star_placeholder(graph_data, source, destination)
        else:
            path = []

        if path:
            st.markdown(
                f"<h4 style='color:#FACC15;text-align:center;'>✅ Path found using {algo}: {' ➝ '.join(path)}</h4>",
                unsafe_allow_html=True
            )
            draw_graph(graph_data, path)
        else:
            st.error("❌ No route found between the selected districts.")
