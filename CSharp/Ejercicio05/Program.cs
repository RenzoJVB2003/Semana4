//Ejercicio05
namespace Ejercicio05
{
    class Program
    {
        static void Main()
        {
            Console.Write("Ingresa tu edad: ");
            int edad = int.Parse(Console.ReadLine()!);
            if (edad >= 18)
            {
                Console.WriteLine("Acceso permitido. Bienvenido al servicio");
            }
            else
            {
                int falta = Math.Abs(18 - edad);
                Console.WriteLine($"Acceso denegado. Te faltan {falta} años para poder acceder.");
            }
        }
    }
}
