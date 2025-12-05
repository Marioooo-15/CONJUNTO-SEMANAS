using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;

namespace GrafoProject
{
    public class Graph<T> where T : IComparable<T>
    {
        private readonly Dictionary<T, List<(T to, double weight)>> adjacencyList = new();

        public void AddVertex(T vertex)
        {
            if (!adjacencyList.ContainsKey(vertex))
            {
                adjacencyList[vertex] = new List<(T, double)>();
            }
        }

        public void AddEdge(T from, T to, double weight = 1.0, bool isDirected = true)
        {
            AddVertex(from);
            AddVertex(to);
            adjacencyList[from].Add((to, weight));
            if (!isDirected)
            {
                adjacencyList[to].Add((from, weight));
            }
        }

        public void ExportToFile(string filename, bool includeWeights = true, bool deduplicateUndirected = false)
        {
            try
            {
                using var writer = new StreamWriter(filename);
                var processedEdges = new HashSet<string>();

                foreach (var vertex in adjacencyList.Keys.OrderBy(v => v))
                {
                    foreach (var (neighbor, weight) in adjacencyList[vertex])
                    {
                        if (deduplicateUndirected)
                        {
                            var v1 = vertex.CompareTo(neighbor) <= 0 ? vertex : neighbor;
                            var v2 = vertex.CompareTo(neighbor) <= 0 ? neighbor : vertex;
                            var key = $"{v1}-{v2}";
                            if (!processedEdges.Add(key)) continue;
                        }

                        var line = includeWeights ? $"{vertex} {neighbor} {weight:F1}" : $"{vertex} {neighbor}";
                        writer.WriteLine(line);
                    }
                }
                Console.WriteLine($"✅ Archivo '{filename}' exportado exitosamente.");
            }
            catch (Exception ex)
            {
                Console.WriteLine($"❌ Error al exportar archivo: {ex.Message}");
            }
        }

        public int GetOutDegree(T vertex) => adjacencyList.ContainsKey(vertex) ? adjacencyList[vertex].Count : 0;
    }

    class Program
    {
        static void Main()
        {
            Console.WriteLine("🌍 === Generando Mapa de Tráfico === 🌍");

            // Grafo No Dirigido
            var undirected = new Graph<string>();
            undirected.AddEdge("A", "B", 2.0, false);
            undirected.AddEdge("A", "C", 3.0, false);
            undirected.AddEdge("B", "D", 1.0, false);
            undirected.AddEdge("C", "E", 4.0, false);
            undirected.AddEdge("D", "F", 5.0, false);
            undirected.AddEdge("E", "F", 2.0, false);
            undirected.AddEdge("G", "H", 6.0, false);
            
            undirected.ExportToFile("edges_undirected.txt", true, true);

            // Grafo Dirigido
            var directed = new Graph<string>();
            // Bidireccionales como pares dirigidos
            directed.AddEdge("A", "B", 2.0, true); directed.AddEdge("B", "A", 2.0, true);
            directed.AddEdge("A", "C", 3.0, true); directed.AddEdge("C", "A", 3.0, true);
            directed.AddEdge("B", "D", 1.0, true); directed.AddEdge("D", "B", 1.0, true);
            directed.AddEdge("C", "E", 4.0, true); directed.AddEdge("E", "C", 4.0, true);
            directed.AddEdge("D", "F", 5.0, true); directed.AddEdge("F", "D", 5.0, true);
            directed.AddEdge("E", "F", 2.0, true); directed.AddEdge("F", "E", 2.0, true);
            directed.AddEdge("G", "H", 6.0, true); directed.AddEdge("H", "G", 6.0, true);
            
            // Unidireccionales
            directed.AddEdge("A", "G", 1.0, true);
            directed.AddEdge("B", "H", 3.0, true);
            directed.AddEdge("C", "D", 2.0, true);
            directed.AddEdge("F", "E", 4.0, true);
            directed.AddEdge("H", "A", 5.0, true);

            directed.ExportToFile("edges_directed.txt", true, false);
        }
    }
}
