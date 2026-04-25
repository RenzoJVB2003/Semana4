// Ejercicio01
namespace Ejercicio01
{
    class Program
    {
        static void Main()
        {
            // Ejercicio 1: Descuento por compra mínima

            Console.Write("Ingresa el monto de la compra: S/.");
            double monto = double.Parse(Console.ReadLine()!);

            double descuento;

            if (monto >= 100)
                descuento = monto * 0.10;
            else
                descuento = 0;

            double total = monto - descuento;

            Console.WriteLine($"Monto:     S/.{monto:F2}");
            Console.WriteLine($"Descuento: S/.{descuento:F2}");
            Console.WriteLine($"Total:     S/.{total:F2}");
        }
    }
}