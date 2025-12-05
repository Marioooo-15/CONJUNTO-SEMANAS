using System;
using System.Collections.Generic;

namespace Consolidacion
{
    class Ejercicios
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Laboratorio de Consolidación ===");

            // Ejercicio 2: Formas de formar un número (1 o 2 pasos)
            Console.WriteLine("\n--- Ejercicio 2: Formas (n=5) ---");
            Console.WriteLine($"Ingenuo: {FormasIngenuo(5)}");
            Console.WriteLine($"Memo: {FormasMemo(5)}");
            Console.WriteLine($"Tabla: {FormasTabla(5)}");

            // Ejercicio 3: Cambio de Monedas
            Console.WriteLine("\n--- Ejercicio 3: Monedas (n=6) ---");
            Console.WriteLine($"Mínimo monedas para 6: {MinMonedas(6)}");
            Console.WriteLine($"Mínimo monedas para 10: {MinMonedas(10)}");

            // Ejercicio 4: Fibonacci Corregido
            Console.WriteLine("\n--- Ejercicio 4: Fibonacci Corregido (n=10) ---");
            Console.WriteLine($"Fib(10): {FibonacciDpCorrecto(10)}");
        }

        // --- Ejercicio 2: Transformación Guiada ---
        
        // Versión Ingenua
        static int FormasIngenuo(int n)
        {
            if (n <= 0) return 1; // Asumimos 1 forma para 0 (no hacer nada) o negativos como caso base de parada
            if (n == 1) return 1;
            return FormasIngenuo(n - 1) + FormasIngenuo(n - 2);
        }

        // Versión Memoización
        static Dictionary<int, int> memoFormas = new Dictionary<int, int>();
        static int FormasMemo(int n)
        {
            if (n <= 0) return 1;
            if (n == 1) return 1;
            
            if (memoFormas.ContainsKey(n)) return memoFormas[n];
            
            int res = FormasMemo(n - 1) + FormasMemo(n - 2);
            memoFormas[n] = res;
            return res;
        }

        // Versión Tabulación (Bottom-Up)
        static int FormasTabla(int n)
        {
            if (n <= 1) return 1;
            
            int[] dp = new int[n + 1];
            dp[0] = 1;
            dp[1] = 1;
            
            for (int i = 2; i <= n; i++)
            {
                dp[i] = dp[i - 1] + dp[i - 2];
            }
            return dp[n];
        }

        // --- Ejercicio 3: Cambio de Monedas ---
        static int MinMonedas(int n)
        {
            int[] monedas = { 1, 3, 4 };
            if (n == 0) return 0;
            if (n < 0) return int.MaxValue;

            int[] dp = new int[n + 1];
            Array.Fill(dp, int.MaxValue); // Inicializar con infinito
            dp[0] = 0;

            for (int i = 1; i <= n; i++)
            {
                foreach (int moneda in monedas)
                {
                    if (i >= moneda && dp[i - moneda] != int.MaxValue)
                    {
                        dp[i] = Math.Min(dp[i], dp[i - moneda] + 1);
                    }
                }
            }

            return dp[n] == int.MaxValue ? -1 : dp[n];
        }

        // --- Ejercicio 4: Debugging DP ---
        static int FibonacciDpCorrecto(int n)
        {
            if (n <= 1) return n; // Manejo correcto de n=0, n=1

            // Error 1: Tamaño del array debe ser n+1 para acceder a dp[n]
            int[] dp = new int[n + 1];
            
            dp[0] = 0; // Caso base explícito
            dp[1] = 1;
            
            // Error 2: Rango debe incluir n, así que i <= n
            for (int i = 2; i <= n; i++)
            {
                dp[i] = dp[i - 1] + dp[i - 2];
            }
            
            // Error 3: Ahora dp[n] es seguro
            return dp[n];
        }
    }
}
