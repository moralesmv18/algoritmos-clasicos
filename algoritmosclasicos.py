# Importa las bibliotecas necesarias para la interfaz gráfica y el manejo de texto.
import tkinter as tk
from tkinter import messagebox
import textwrap

# --- Sección de Datos: Información de Algoritmos ---
# Un diccionario global para almacenar los detalles de cada algoritmo.
# Esto hace que el código sea fácil de mantener y expandir.
# La clave es el nombre del algoritmo y el valor es otro diccionario con su historia y código.
ALGORITMOS = {
    "Algoritmo de Euclides": {
        "historia": """
El Algoritmo de Euclides, uno de los más antiguos, se encuentra en "Los Elementos" de Euclides, alrededor del año 300 a.C. Se utiliza para encontrar el máximo común divisor (MCD) de dos números. Su método se basa en el principio de que el MCD no cambia si el número más grande se reemplaza por el residuo de la división.
        """,
        "codigo": """
# Algoritmo de Euclides (MCD) en Python
# Este algoritmo utiliza un bucle 'while' para reducir los números hasta encontrar el MCD.
def mcd_euclides(a: int, b: int) -> int:
    # El bucle continúa mientras 'b' no sea cero.
    while b:
        # Aquí se aplica el truco clave: 'a' se convierte en 'b', y 'b' se convierte en el residuo de a / b.
        a, b = b, a % b
    # Cuando 'b' es 0, 'a' contiene el MCD.
    return a

if __name__ == "__main__":
    # Ejemplo de uso:
    num1 = 48
    num2 = 18
    resultado = mcd_euclides(num1, num2)
    print(f"El MCD de {num1} y {num2} es: {resultado}")
        """
    },
    "Criba de Eratóstenes": {
        "historia": """
La Criba de Eratóstenes fue ideada por el matemático griego Eratóstenes de Cirene (c. 276–194 a.C.). Es un algoritmo eficiente para encontrar todos los números primos hasta un límite dado. La técnica consiste en eliminar repetidamente los múltiplos de cada número primo, comenzando por el 2, marcando los números que no son primos.
        """,
        "codigo": """
// Criba de Eratóstenes en Java
import java.util.Arrays;

public class CribaDeEratostenes {
    // El método 'criba' toma un número 'n' y encuentra todos los primos hasta 'n'.
    public void criba(int n) {
        // Se crea un array booleano 'esPrimo' para marcar si un número es primo.
        boolean[] esPrimo = new boolean[n + 1];
        // Inicialmente, se asume que todos los números son primos.
        Arrays.fill(esPrimo, true);
        esPrimo[0] = false;
        if (n >= 1) esPrimo[1] = false;

        // Se itera desde 2, el primer número primo.
        for (int p = 2; p * p <= n; p++) {
            // Si 'p' es primo, se marcan todos sus múltiplos como no primos.
            if (esPrimo[p]) {
                for (int i = p * p; i <= n; i += p) {
                    esPrimo[i] = false;
                }
            }
        }
    }
}
        """
    },
    "Ordenamiento por Selección": {
        "historia": """
El Ordenamiento por Selección (Selection Sort) es uno de los algoritmos de ordenamiento más sencillos. Su lógica divide la lista en una parte ordenada y una no ordenada. En cada paso, encuentra el elemento más pequeño en la parte no ordenada y lo intercambia con el primer elemento de esa parte.
        """,
        "codigo": """
// Ordenamiento por Selección en C++
#include <iostream>
#include <vector>
#include <algorithm>

// La función toma un vector de enteros por referencia para modificarlo directamente.
void selectionSort(std::vector<int>& arr) {
    int n = arr.size();
    // Bucle principal para recorrer la lista, de 0 hasta el penúltimo elemento.
    for (int i = 0; i < n - 1; i++) {
        // Se asume que el elemento actual es el más pequeño.
        int min_idx = i;
        // Bucle interno para encontrar el elemento más pequeño en la parte no ordenada.
        for (int j = i + 1; j < n; j++)
            if (arr[j] < arr[min_idx])
                min_idx = j;
        // Si se encontró un elemento más pequeño, se intercambian.
        if (min_idx != i) {
            std::swap(arr[i], arr[min_idx]);
        }
    }
}
        """
    },
    "Búsqueda Binaria": {
        "historia": """
La Búsqueda Binaria es un algoritmo de búsqueda muy rápido, pero su uso requiere que el array esté previamente ordenado. Su lógica se basa en el principio de "divide y vencerás": en cada paso, el algoritmo elimina la mitad del espacio de búsqueda, lo que reduce drásticamente el número de comparaciones necesarias.
        """,
        "codigo": """
# Búsqueda Binaria en Python
# La función busca un 'target' en un array 'arr' y devuelve su índice.
def binary_search(arr: list, target: int) -> int:
    # Se definen los límites de búsqueda: 'low' para el inicio y 'high' para el final.
    low, high = 0, len(arr) - 1
    # El bucle continúa mientras el rango de búsqueda sea válido.
    while low <= high:
        # Se calcula el índice del elemento central.
        mid = (low + high) // 2
        # Se compara el valor central con el objetivo.
        if arr[mid] == target:
            return mid # ¡Encontrado!
        elif arr[mid] < target:
            # Si el valor central es menor, se ignora la mitad izquierda.
            low = mid + 1
        else:
            # Si el valor central es mayor, se ignora la mitad derecha.
            high = mid - 1
    # Si el bucle termina, el elemento no está en la lista.
    return -1
        """
    },
    "Sucesión de Fibonacci": {
        "historia": """
La Sucesión de Fibonacci es una serie de números donde cada número es la suma de los dos anteriores, comenzando con 0 y 1. Fue introducida en el mundo occidental por el matemático italiano Leonardo de Pisa, apodado Fibonacci, en su libro "Liber Abaci" en 1202.
        """,
        "codigo": """
// Sucesión de Fibonacci (Iterativa) en Java
public class FibonacciIterativo {
    // La función genera la secuencia de Fibonacci de forma iterativa, sin recursión.
    public void fibonacci(int n) {
        if (n <= 0) return;
        
        int a = 0, b = 1;
        // El bucle genera 'n' números de la secuencia.
        for (int i = 0; i < n; i++) {
            System.out.print(a + " ");
            // Se calcula el siguiente número de la secuencia.
            int temp = a;
            a = b;
            b = temp + b;
        }
    }
}
        """
    },
    "Verificación de Palíndromos": {
        "historia": """
Un Palíndromo es una palabra, frase o número que se lee igual de izquierda a derecha que de derecha a izquierda. La palabra proviene del griego "palin dromos" ("volver a recorrer"). La verificación de palíndromos es un ejercicio común para practicar la manipulación de cadenas de texto y bucles.
        """,
        "codigo": """
// Verificación de Palíndromos en C++
#include <iostream>
#include <string>

// La función toma una cadena 's' y determina si es un palíndromo.
bool esPalindromo(const std::string& s) {
    // Se usan dos punteros: 'left' para el inicio y 'right' para el final.
    int left = 0, right = s.length() - 1;
    // El bucle continúa mientras los punteros no se crucen.
    while (left < right) {
        // Si los caracteres no coinciden, no es un palíndromo.
        if (s[left] != s[right]) return false;
        // Los punteros se mueven hacia el centro.
        left++;
        right--;
    }
    // Si el bucle termina, todos los caracteres coincidieron.
    return true;
}
        """
    },
    "Decimal a Binario": {
        "historia": """
La conversión entre sistemas numéricos es fundamental en la informática. El sistema decimal (base 10) es el que usamos a diario, mientras que el sistema binario (base 2) es el lenguaje de las computadoras. Convertir un número decimal a binario es un proceso simple que usa la división sucesiva por 2 y los residuos.
        """,
        "codigo": """
# Convertir Decimal a Binario en Python
# La función toma un número decimal 'n' y devuelve su representación binaria en una cadena.
def decimal_a_binario(n: int) -> str:
    # Caso especial para el 0.
    if n == 0: return "0"
    
    binario = ""
    # El bucle continúa mientras el número sea mayor que cero.
    while n > 0:
        # El residuo de la división por 2 (0 o 1) se añade al inicio de la cadena.
        binario = str(n % 2) + binario
        # El número se divide por 2 para la siguiente iteración.
        n //= 2
    return binario
        """
    },
    "Números Armstrong": {
        "historia": """
Un Número Armstrong (o narcisista) es un número que es igual a la suma de sus propios dígitos elevados a la potencia del número de dígitos. Por ejemplo, 153 es un número Armstrong porque 1³ + 5³ + 3³ = 153. Este es un problema matemático recreativo para practicar la descomposición de números.
        """,
        "codigo": """
// Números Armstrong en Java
import java.lang.Math;

public class NumeroArmstrong {
    // La función toma un número 'n' y verifica si es un número Armstrong.
    public boolean esArmstrong(int n) {
        if (n < 0) return false;
        int original = n;
        int suma = 0;
        // Se calcula el número de dígitos para la potencia.
        int numDigitos = String.valueOf(n).length();
        int temp = n;
        // Bucle para extraer cada dígito y calcular su potencia.
        while (temp > 0) {
            int digito = temp % 10;
            suma += Math.pow(digito, numDigitos);
            temp /= 10;
        }
        // Se compara la suma con el número original.
        return suma == original;
    }
}
        """
    }
}

# --- Sección de Funciones de la Interfaz Gráfica ---

# Maneja el evento de pasar el mouse sobre un botón.
def on_enter(e):
    e.widget['background'] = '#2980b9'  # Cambia el color del botón

# Maneja el evento de salir el mouse del botón.
def on_leave(e):
    e.widget['background'] = '#3498db'  # Restaura el color original

# Muestra la historia y el código de un algoritmo en una nueva ventana.
def mostrar_info(algoritmo):
    info = ALGORITMOS.get(algoritmo)
    if info:
        # Formatea la historia para que se ajuste al ancho de la ventana.
        historia = textwrap.fill(info["historia"].strip(), width=70)
        codigo = info["codigo"].strip()
        
        # Crea y configura la ventana de información.
        info_window = tk.Toplevel()
        info_window.title(algoritmo)
        info_window.geometry("650x550")
        info_window.configure(bg="#f9f9f9")
        
        main_frame = tk.Frame(info_window, padx=25, pady=25, bg="#f9f9f9")
        main_frame.pack(expand=True, fill='both')

        # Etiqueta para el título del algoritmo.
        title_label = tk.Label(main_frame, text=algoritmo, font=("Helvetica", 20, "bold"), fg="#2c3e50", bg="#f9f9f9")
        title_label.pack(pady=(0, 15))

        # Frame y etiqueta para la sección de historia.
        historia_frame = tk.LabelFrame(main_frame, text="Historia y Contexto", font=("Helvetica", 14, "bold"), fg="#34495e", bg="#ecf0f1", padx=10, pady=10)
        historia_frame.pack(fill='x', pady=10)
        historia_text = tk.Label(historia_frame, text=historia, justify=tk.LEFT, font=("Helvetica", 12), wraplength=550, bg="#ecf0f1")
        historia_text.pack()
        
        # Frame, barra de desplazamiento y cuadro de texto para el código.
        codigo_frame = tk.LabelFrame(main_frame, text="Código de Ejemplo", font=("Helvetica", 14, "bold"), fg="#34495e", bg="#ecf0f1", padx=10, pady=10)
        codigo_frame.pack(fill='both', expand=True, pady=10)
        
        scroll_y = tk.Scrollbar(codigo_frame)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        codigo_text = tk.Text(codigo_frame, height=10, font=("Courier", 10), bg="#ecf0f1", bd=0, yscrollcommand=scroll_y.set)
        codigo_text.insert(tk.END, codigo)
        codigo_text.config(state=tk.DISABLED) # Evita que el usuario edite el código
        codigo_text.pack(expand=True, fill='both')
        
        scroll_y.config(command=codigo_text.yview)

# --- Sección Principal del Programa ---

def main():
    """Función principal para configurar la ventana y los botones."""
    # Crea la ventana principal.
    root = tk.Tk()
    root.title("Algoritmos Clásicos")
    root.geometry("600x500")
    root.configure(bg="#f4f4f4")

    # Frame para centrar el contenido.
    main_frame = tk.Frame(root, bg="#f4f4f4")
    main_frame.pack(expand=True, pady=20)

    # Etiqueta de título principal.
    label_title = tk.Label(main_frame, text=" Algoritmos Clásicos", font=("Helvetica", 24, "bold"), bg="#f4f4f4", fg="#333")
    label_title.pack(pady=(0, 30))
    
    # Crea un botón para cada algoritmo del diccionario.
    for nombre in ALGORITMOS.keys():
        btn = tk.Button(main_frame, text=nombre, font=("Helvetica", 14, "bold"), 
                        command=lambda n=nombre: mostrar_info(n),
                        width=25, height=2, bd=0, relief="flat", bg="#3498db", fg="white")
        # Asocia los eventos de pasar el mouse para los efectos visuales.
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn.pack(pady=8)
    
    # Inicia el bucle principal de la interfaz gráfica.
    root.mainloop()

# Este bloque asegura que el código se ejecute solo cuando el archivo se inicie directamente.
if __name__ == "__main__":
    main()