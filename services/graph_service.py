import networkx as nx

class GraphService:
    def __init__(self):
        self.graph = nx.Graph()
        
    def add_characters(self, characters):
        for char in characters:
            self.graph.add_node(char['name'], type='character', aliases=char.get('aliases', []), description=char.get('description', ''))
            
    def add_relationships(self, relationships):
        for rel in relationships:
            self.graph.add_edge(rel['source'], rel['target'], relation=rel['relation'], confidence=rel.get('confidence', 1.0))
            
    def get_cytoscape_data(self):
        """Converts NetworkX graph to Cytoscape.js format"""
        elements = []
        for node, data in self.graph.nodes(data=True):
            elements.append({
                "data": {"id": node, "label": node, **data}
            })
        for source, target, data in self.graph.edges(data=True):
            elements.append({
                "data": {"source": source, "target": target, "label": data['relation']}
            })
        return elements
        
    def get_analytics(self):
        if not self.graph.nodes:
            return {"total_characters": 0, "most_connected": "N/A", "density": 0}
            
        degrees = dict(self.graph.degree())
        most_connected = max(degrees, key=degrees.get) if degrees else "N/A"
        density = nx.density(self.graph)
        
        return {
            "total_characters": len(self.graph.nodes),
            "most_connected": most_connected,
            "density": round(density, 4)
        }
