using System;
using System.Collections.Generic;
using System.Diagnostics;

namespace TorresHanoi
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Torres de Hanoi: Recursividad vs Iteración ===");
            
            int[] testCases = { 3, 5, 10, 15, 20 }; // n=20 ya toma tiempo significativo

            foreach (int n in testCases)
            {
                Console.WriteLine($"\n--- Resolviendo para n = {n} discos ---");

                // 1. Medir Recursivo
                Stopwatch sw = Stopwatch.StartNew();
                var movesRec = HanoiRecursivo(n, 'A', 'C', 'B');
                sw.Stop();
                long ticksRec = sw.ElapsedTicks;
                Console.WriteLine($"Recursivo: {movesRec.Count} movimientos. Tiempo: {ticksRec} ticks");

                // 2. Medir Iterativo
                sw.Restart();
                var movesIter = HanoiIterativo(n, 'A', 'C', 'B');
                sw.Stop();
                long ticksIter = sw.ElapsedTicks;
                Console.WriteLine($"Iterativo: {movesIter.Count} movimientos. Tiempo: {ticksIter} ticks");

                // Verificación básica
                if (movesRec.Count != movesIter.Count)
                {
                    Console.WriteLine("¡ERROR! Diferente número de movimientos.");
                }
            }
        }

        // --- Implementación Recursiva ---
        static List<string> HanoiRecursivo(int n, char origen, char destino, char auxiliar)
        {
            var moves = new List<string>();
            
            void Solve(int k, char from, char to, char aux)
            {
                if (k == 0) return;
                
                Solve(k - 1, from, aux, to);
                moves.Add($"{from} -> {to}");
                Solve(k - 1, aux, to, from);
            }
            
            Solve(n, origen, destino, auxiliar);
            return moves;
        }

        // --- Implementación Iterativa ---
        static List<string> HanoiIterativo(int n, char A, char B, char C)
        {
            var moves = new List<string>();

            // Definir el ciclo del disco más pequeño
            // Si n es par: A -> B -> C -> A
            // Si n es impar: A -> C -> B -> A
            var cicloImpar = new (char from, char to)[] { (A, C), (C, B), (B, A) };
            var cicloPar   = new (char from, char to)[] { (A, B), (B, C), (C, A) };
            var ciclo = (n % 2 == 1) ? cicloImpar : cicloPar;

            // Rastrear posición de cada disco (1 es el más pequeño)
            var pos = new Dictionary<int, char>();
            for (int d = 1; d <= n; d++) pos[d] = A;

            // Total de movimientos necesarios: 2^n - 1
            // Usamos long para evitar desbordamiento en n grandes, aunque List<string> explotaría memoria antes
            long total = (1L << n) - 1; 
            int idxCiclo = 0;

            // Helper para encontrar el disco superior de una torre
            int TopDisk(char peg)
            {
                for (int d = 1; d <= n; d++)
                    if (pos[d] == peg) return d;
                return int.MaxValue;
            }

            // Helper para mover legalmente entre dos torres (que no son la del disco 1)
            void MoverLegal(char p1, char p2)
            {
                int top1 = TopDisk(p1);
                int top2 = TopDisk(p2);

                // Si una está vacía o tiene un disco más grande, movemos ahí
                if (top1 < top2)
                {
                    pos[top1] = p2;
                    moves.Add($"{p1} -> {p2}");
                }
                else
                {
                    pos[top2] = p1;
                    moves.Add($"{p2} -> {p1}");
                }
            }

            for (long move = 1; move <= total; move++)
            {
                if (move % 2 == 1)
                {
                    // Movimiento impar: Mover disco 1 según su ciclo
                    var (from, to) = ciclo[idxCiclo];
                    idxCiclo = (idxCiclo + 1) % 3;
                    pos[1] = to;
                    moves.Add($"{from} -> {to}");
                }
                else
                {
                    // Movimiento par: Mover el único disco legal que NO sea el 1
                    // Las torres involucradas son las que NO tienen al disco 1 actualmente
                    char peg1 = ' ', peg2 = ' ';
                    char currentPos1 = pos[1];
                    
                    if (currentPos1 == A) { peg1 = B; peg2 = C; }
                    else if (currentPos1 == B) { peg1 = A; peg2 = C; }
                    else { peg1 = A; peg2 = B; }

                    MoverLegal(peg1, peg2);
                }
            }

            return moves;
        }
    }
}
