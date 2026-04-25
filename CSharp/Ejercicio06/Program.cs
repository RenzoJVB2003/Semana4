//Ejercicio06
namespace Ejercicio06
{
    class Program
    {
        static void Main()
        {
            Console.Write("Ingresa el promedio (0-20): ");
            double promedio = double.Parse(Console.ReadLine()!);
            string calificacion;
            if (promedio < 0 || promedio > 20)
                calificacion = "Valor inválido";
            else if (promedio <= 5)
                calificacion = "Deficiente";
            else if (promedio <= 10)
                calificacion = "Regular";
            else if (promedio <= 14)
                calificacion = "Bueno";
            else
                calificacion = "Excelente";
            Console.WriteLine($"Calificación: {calificacion}");
        }
    }
}
