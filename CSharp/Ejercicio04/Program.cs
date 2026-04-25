//Ejercicio04
namespace Ejercicio04
{
    class Program
    {
        static void Main()
        {
            Console.Write("Ingresa la categoría (A/B/C): ");
            string categoria = Console.ReadLine()!.ToUpper();
            Console.Write("Horas trabajadas: ");
            double horas = double.Parse(Console.ReadLine()!);
            Console.Write("Años de servicio: ");
            int años = int.Parse(Console.ReadLine()!);
            double tarifa;
            if (categoria == "A")
                tarifa = 33.50;
            else if (categoria == "B")
                tarifa = 29.80;
            else if (categoria == "C")
                tarifa = 25.70;
            else
                tarifa = 0;

            double bonif;

            if (años <= 3)
                bonif = 0.00;
            else if (años <= 10)
                bonif = 0.10;
            else if (años <= 17)
                bonif = 0.20;
            else
                bonif = 0.30;
            double sueldoBase = tarifa * horas;
            double sueldoFinal = sueldoBase * (1 + bonif);
            Console.WriteLine($"Sueldo base:  S/.{sueldoBase:F2}");
            Console.WriteLine($"Bonificación: {bonif * 100:F0}%");
            Console.WriteLine($"Sueldo final: S/.{sueldoFinal:F2}");
        }
    }
}
