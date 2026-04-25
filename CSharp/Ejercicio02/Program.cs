//Ejercicio02
namespace Ejercicio02
{
    class Program
    {
        static void Main()
        {
            Console.WriteLine("Menú de operaciones");
            Console.WriteLine("1. Calcular área de un círculo");
            Console.WriteLine("2. Calcular área de un cuadrado");
            Console.WriteLine("3. Calcular área de un triángulo");
            Console.WriteLine("4. Salir");
            Console.Write("Seleccione una opción (1-4): ");
            int opcion = int.Parse(Console.ReadLine()!);

            switch (opcion)
            {
                case 1:
                    Console.Write("Radio del círculo: ");
                    double radio = double.Parse(Console.ReadLine()!);
                    double areaCirulo = Math.PI * radio * radio;
                    Console.WriteLine($"Área del círculo: {areaCirulo:F2}");
                    break;

                case 2:
                    Console.Write("Lado del cuadrado: ");
                    double lado = double.Parse(Console.ReadLine()!);
                    double areaCuadrado = lado * lado;
                    Console.WriteLine($"Área del cuadrado: {areaCuadrado:F2}");
                    break;

                case 3:
                    Console.Write("Base del triángulo: ");
                    double Base = double.Parse(Console.ReadLine()!);
                    Console.Write("Altura del triángulo: ");
                    double altura = double.Parse(Console.ReadLine()!);
                    double areaTriangulo = (Base * altura) / 2;
                    Console.WriteLine($"Área del triángulo: {areaTriangulo:F2}");
                    break;

                case 4:
                    Console.WriteLine("Saliendo");
                    break;

                default:
                    Console.WriteLine("Opción inválida.");
                    break;
            }
        }
    }
}