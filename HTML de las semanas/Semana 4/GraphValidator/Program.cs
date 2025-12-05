using System;
using System.Collections.Generic;
using System.Linq;

namespace GraphValidator
{
    public static class Validator
    {
        public static bool IsGraphicalSequence(List<int> degrees)
        {
            if (degrees == null || degrees.Count == 0) return true;
            
            // Copia para no mutar original
            var seq = new List<int>(degrees);
            
            // Ordenar descendente
            seq.Sort((a, b) => b.CompareTo(a));
            
            // Chequeo rápido: suma par
            if (seq.Sum() % 2 != 0) return false;
            
            while (seq.Count > 0)
            {
                int d1 = seq[0];
                seq.RemoveAt(0);
                
                if (d1 == 0) return true; // Todos ceros (o ceros restantes)
                if (d1 > seq.Count) return false; // Imposible conectar
                
                // Restar 1 a los siguientes d1 elementos
                for (int i = 0; i < d1; i++)
                {
                    seq[i]--;
                    if (seq[i] < 0) return false;
                }
                
                // Reordenar
                seq.Sort((a, b) => b.CompareTo(a));
            }
            
            return true;
        }
    }

    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Validación de Secuencias Gráficas (Havel-Hakimi) ===");
            
            var testCases = new List<(List<int> seq, bool expected)>
            {
                (new List<int>{4, 3, 3, 2, 2, 2, 1, 1}, true),
                (new List<int>{3, 2, 2, 1}, true),
                (new List<int>{3, 3, 3, 1}, false), // Ejemplo corregido
                (new List<int>{5, 5, 4, 3, 2, 1}, false),
                (new List<int>{3, 3, 3, 3}, true) // K4
            };

            foreach (var (seq, expected) in testCases)
            {
                bool result = Validator.IsGraphicalSequence(seq);
                string status = result == expected ? "PASS" : "FAIL";
                Console.WriteLine($"Secuencia: [{string.Join(", ", seq)}] -> {result} (Esperado: {expected}) [{status}]");
            }
        }
    }
}
