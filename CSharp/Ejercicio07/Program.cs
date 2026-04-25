//Ejercicio07
namespace Ejercicio07
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.Write("Nota parcial: ");
            double parcial = double.Parse(Console.ReadLine()!);
            Console.Write("Nota final: ");
            double final = double.Parse(Console.ReadLine()!);
            Console.Write("Práctica 1: ");
            double p1 = double.Parse(Console.ReadLine()!);
            Console.Write("Práctica 2: ");
            double p2 = double.Parse(Console.ReadLine()!);
            Console.Write("Práctica 3: ");
            double p3 = double.Parse(Console.ReadLine()!);
            double promPrac = (p1 + p2 + p3 - Math.Min(p1, Math.Min(p2, p3))) / 2;
            double promFinal = (parcial + final + promPrac) / 3;
            string calificacion;
            if (promFinal >= 18)
                calificacion = "Excelente";
            else if (promFinal >= 14)
                calificacion = "Bueno";
            else if (promFinal >= 10)
                calificacion = "Regular";
            else
                calificacion = "Deficiente";
            Console.WriteLine($"Promedio prácticas: {promPrac:F2}");
            Console.WriteLine($"Promedio final:     {promFinal:F2}");
            Console.WriteLine($"Calificación:       {calificacion}");
        }
    }
}
