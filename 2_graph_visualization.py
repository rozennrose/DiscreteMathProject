import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 

def generate_simple_graph(num_nodes, num_edges):
    if num_nodes <= 0: return nx.Graph()
    G = nx.Graph()
    G.add_nodes_from(range(1, num_nodes + 1))
    
    edges_added = 0
    for i in range(1, num_nodes):
        if edges_added < num_edges:
            G.add_edge(i, i + 1)
            edges_added += 1
        else:
            break
            
    while edges_added < num_edges:
        u = np.random.randint(1, num_nodes + 1)
        v = np.random.randint(1, num_nodes + 1)
        if u != v and not G.has_edge(u, v):
            G.add_edge(u, v)
            edges_added += 1
    
    return G

def main():
    st.title("Graph Visualization")
    
    num_nodes = st.number_input("Enter the number of nodes:", min_value=1, max_value=20, value=5)
    max_edges = num_nodes * (num_nodes - 1) // 2
    num_edges = st.number_input("Enter the number of edges:", min_value=0, max_value=max_edges, value=4)
    
    if st.button("Generate Graph"):
        G = generate_simple_graph(num_nodes, num_edges)
        
        st.subheader("Generated Graph")
        fig, ax = plt.subplots(figsize=(6, 6))
        pos = nx.spring_layout(G, seed=42) 
        
        nx.draw(G, pos, with_labels=True, node_size=1500, node_color='skyblue', font_size=12, font_weight='bold', ax=ax)
        st.pyplot(fig)

        st.markdown("---")

        st.header("📌 Degree of Each Node")
        degrees = dict(G.degree())
        degree_df = pd.DataFrame(list(degrees.items()), columns=['Node', 'Degree'])
        st.table(degree_df)

        st.markdown("---")

        st.header("📌 Adjacency Matrix")
        adj_matrix = nx.adjacency_matrix(G).todense()
        nodes = list(G.nodes())
        adj_df = pd.DataFrame(adj_matrix, index=nodes, columns=nodes)
        adj_df.index.name = "Nodes"
        st.table(adj_df)

if __name__ == "__main__":
    main()