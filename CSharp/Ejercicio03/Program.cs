//Ejercicio03
namespace Ejercicio03
{
    class Program
    {
        static void Main()
        {
            Console.Write("Ingresa tu peso (kg): ");
            double peso = double.Parse(Console.ReadLine()!);
            Console.Write("Ingresa tu estatura (m): ");
            double estatura = double.Parse(Console.ReadLine()!);
            double imc = peso / Math.Pow(estatura, 2);
            string clasificacion;
            string color;
            if (imc < 18.5)
            {
                clasificacion = "Bajo peso";
                color = "Azul";
            }
            else if (imc < 25)
            {
                clasificacion = "Normal";
                color = "Verde";
            }
            else if (imc < 30)
            {
                clasificacion = "Sobrepeso";
                color = "Amarillo";
            }
            else
            {
                clasificacion = "Obesidad";
                color = "Rojo";
            }
            Console.WriteLine($"IMC:            {imc:F2}");
            Console.WriteLine($"Clasificación:  {clasificacion}");
            Console.WriteLine($"Color:          {color}");
        }
    }
}
