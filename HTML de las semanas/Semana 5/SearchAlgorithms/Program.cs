using System;
using System.Collections.Generic;
using System.Linq;

namespace SearchAlgorithms
{
    public class Graph<T> where T : notnull
    {
        private readonly Dictionary<T, List<T>> adj = new();

        public void AddEdge(T u, T v)
        {
            if (!adj.ContainsKey(u)) adj[u] = new List<T>();
            if (!adj.ContainsKey(v)) adj[v] = new List<T>();
            adj[u].Add(v);
            adj[v].Add(u); // No dirigido para este ejemplo
        }

        public void BFS(T start)
        {
            Console.WriteLine($"\n🌊 BFS desde {start}:");
            var visited = new HashSet<T>();
            var queue = new Queue<T>();

            visited.Add(start);
            queue.Enqueue(start);

            while (queue.Count > 0)
            {
                var current = queue.Dequeue();
                Console.Write($"{current} -> ");

                if (adj.ContainsKey(current))
                {
                    foreach (var neighbor in adj[current])
                    {
                        if (!visited.Contains(neighbor))
                        {
                            visited.Add(neighbor);
                            queue.Enqueue(neighbor);
                        }
                    }
                }
            }
            Console.WriteLine("FIN");
        }

        public void DFS_Iterative(T start)
        {
            Console.WriteLine($"\n🌲 DFS Iterativo desde {start}:");
            var visited = new HashSet<T>();
            var stack = new Stack<T>();

            stack.Push(start);

            while (stack.Count > 0)
            {
                var current = stack.Pop();

                if (!visited.Contains(current))
                {
                    visited.Add(current);
                    Console.Write($"{current} -> ");

                    if (adj.ContainsKey(current))
                    {
                        // Apilar en orden inverso para visitar en orden "natural" si se desea,
                        // pero DFS no garantiza orden específico de vecinos.
                        // Aquí simplemente apilamos.
                        foreach (var neighbor in ((IEnumerable<T>)adj[current]).Reverse()) 
                        {
                            if (!visited.Contains(neighbor))
                            {
                                stack.Push(neighbor);
                            }
                        }
                    }
                }
            }
            Console.WriteLine("FIN");
        }

        public void DFS_Recursive(T start)
        {
            Console.WriteLine($"\n🌲 DFS Recursivo desde {start}:");
            var visited = new HashSet<T>();
            DFS_Recursive_Helper(start, visited);
            Console.WriteLine("FIN");
        }

        private void DFS_Recursive_Helper(T node, HashSet<T> visited)
        {
            visited.Add(node);
            Console.Write($"{node} -> ");

            if (adj.ContainsKey(node))
            {
                foreach (var neighbor in adj[node])
                {
                    if (!visited.Contains(neighbor))
                    {
                        DFS_Recursive_Helper(neighbor, visited);
                    }
                }
            }
        }
    }

    class Program
    {
        static void Main()
        {
            var g = new Graph<string>();
            // Grafo del ejemplo: A-B, A-C, B-D, B-E, C-F, E-G
            g.AddEdge("A", "B");
            g.AddEdge("A", "C");
            g.AddEdge("B", "D");
            g.AddEdge("B", "E");
            g.AddEdge("C", "F");
            g.AddEdge("E", "G");

            g.BFS("A");
            g.DFS_Iterative("A");
            g.DFS_Recursive("A");
        }
    }
}
