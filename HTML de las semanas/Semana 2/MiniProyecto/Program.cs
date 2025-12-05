using System;
using System.Collections.Generic;

namespace MiniProyecto
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Mini-Proyecto: Suma Máxima Sin Adyacentes ===");
            
            int[] casas = { 2, 7, 9, 3, 1 };
            Console.WriteLine($"\nCasas: [{string.Join(", ", casas)}]");
            
            Console.WriteLine($"Max Robo (Memo): {RobarMemo(casas)}");
            Console.WriteLine($"Max Robo (Tabla): {RobarTabla(casas)}");
            
            int[] casas2 = { 10, 2, 3, 20, 5 };
            Console.WriteLine($"\nCasas: [{string.Join(", ", casas2)}]");
            Console.WriteLine($"Max Robo (Memo): {RobarMemo(casas2)}"); // Esperado: 10 + 20 + 5 = 35? No, 10+20=30? No, 10+20+5 no se puede (10 y 20 ok, 5 adyacente a 20 no). 10+20=30. O 10+3+5=18. O 2+20=22. Mejor: 10 + 20 = 30.
            // Espera: 10 (i=0), 3 (i=2), 5 (i=4) -> 18.
            // O: 10 (i=0), 20 (i=3) -> 30.
            // O: 2 (i=1), 20 (i=3) -> 22.
            // Correcto: 30.
            Console.WriteLine($"Max Robo (Tabla): {RobarTabla(casas2)}");
        }

        // --- Enfoque Memoización ---
        static Dictionary<int, int> memo = new Dictionary<int, int>();
        
        static int RobarMemo(int[] nums)
        {
            memo.Clear();
            return Solve(nums, nums.Length - 1);
        }

        static int Solve(int[] nums, int i)
        {
            if (i < 0) return 0;
            if (memo.ContainsKey(i)) return memo[i];

            // Decisión:
            // 1. Robar esta casa 'i' -> Sumo nums[i] y salto a 'i-2'
            // 2. No robar esta casa -> Salto a 'i-1' (mantengo lo mejor hasta ahí)
            int robar = nums[i] + Solve(nums, i - 2);
            int noRobar = Solve(nums, i - 1);

            int res = Math.Max(robar, noRobar);
            memo[i] = res;
            return res;
        }

        // --- Enfoque Tabulación ---
        static int RobarTabla(int[] nums)
        {
            if (nums.Length == 0) return 0;
            if (nums.Length == 1) return nums[0];

            int n = nums.Length;
            int[] dp = new int[n];

            // Casos base
            dp[0] = nums[0];
            dp[1] = Math.Max(nums[0], nums[1]);

            for (int i = 2; i < n; i++)
            {
                // Misma lógica: Max(Robar actual + dp[i-2], No robar actual -> dp[i-1])
                dp[i] = Math.Max(nums[i] + dp[i - 2], dp[i - 1]);
            }

            return dp[n - 1];
        }
    }
}
