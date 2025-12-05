using System;
using System.Collections.Generic;
using System.Diagnostics;

namespace PuenteConceptual
{
    class Program
    {
        // Diccionario para Memoización
        static Dictionary<int, long> memo = new Dictionary<int, long>();

        static void Main(string[] args)
        {
            Console.WriteLine("=== Puente Conceptual: De Recursividad a DP ===");
            Console.WriteLine("Problema: Subir escaleras dando 1, 2 o 3 pasos a la vez.\n");

            int[] testCases = { 5, 10, 20, 30, 35 };

            foreach (int n in testCases)
            {
                Console.WriteLine($"--- Calculando para n = {n} escalones ---");

                // Medir Recursivo con Memoización
                memo.Clear();
                Stopwatch sw = Stopwatch.StartNew();
                long resMemo = EscalerasMemo(n);
                sw.Stop();
                Console.WriteLine($"Memoización (Top-Down): {resMemo} formas. Tiempo: {sw.ElapsedTicks} ticks");

                // Medir Iterativo (Bottom-Up)
                sw.Restart();
                long resTabla = EscalerasTabla(n);
                sw.Stop();
                Console.WriteLine($"Tabulación (Bottom-Up): {resTabla} formas. Tiempo: {sw.ElapsedTicks} ticks");
                Console.WriteLine();
            }
        }

        // Enfoque Top-Down: Recursividad + Memoización
        // Recurrencia: f(n) = f(n-1) + f(n-2) + f(n-3)
        static long EscalerasMemo(int n)
        {
            if (n < 0) return 0;
            if (n == 0) return 1; // Llegamos a la cima (o base, conceptualmente 1 forma de "no hacer nada")
            
            if (memo.ContainsKey(n)) return memo[n];

            memo[n] = EscalerasMemo(n - 1) + EscalerasMemo(n - 2) + EscalerasMemo(n - 3);
            return memo[n];
        }

        // Enfoque Bottom-Up: Iterativo + Tabla
        static long EscalerasTabla(int n)
        {
            if (n < 0) return 0;
            if (n == 0) return 1;
            
            // Creamos tabla para almacenar resultados desde 0 hasta n
            long[] dp = new long[n + 1];
            
            // Casos base
            dp[0] = 1;
            if (n >= 1) dp[1] = 1; // 1
            if (n >= 2) dp[2] = 2; // 1+1, 2
            
            // Llenado de la tabla
            for (int i = 3; i <= n; i++)
            {
                dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3];
            }

            return dp[n];
        }
    }
}
