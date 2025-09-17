# Importa las bibliotecas necesarias para la interfaz gráfica y el manejo de texto.
import tkinter as tk
from tkinter import messagebox, simpledialog
import textwrap

# --- Sección de Funciones de Ejemplo con Entrada de Datos ---
# Cada función ahora solicita los valores al usuario antes de ejecutarse.

def ejecutar_mcd_euclides():
    """Ejecuta y muestra el ejemplo del Algoritmo de Euclides con entrada del usuario."""
    try:
        num1 = simpledialog.askinteger("Entrada", "#! Ingresa el primer número (ej: 48):", parent=None)
        if num1 is None: return
        num2 = simpledialog.askinteger("Entrada", "#! Ingresa el segundo número (ej: 18):", parent=None)
        if num2 is None: return
        
        def mcd_euclides(a, b):
            #! Este bucle se ejecuta mientras el segundo número (b) no sea cero.
            #! La lógica se basa en el hecho de que el MCD(a, b) es igual a MCD(b, a % b).
            while b:
                #! Se usa una asignación múltiple: el nuevo 'a' es el viejo 'b',
                #! y el nuevo 'b' es el residuo de la división (a % b).
                a, b = b, a % b
            #! Cuando el residuo es cero, el valor de 'a' es el MCD.
            return a
        
        resultado = mcd_euclides(num1, num2)
        messagebox.showinfo("Resultado", f"#! Algoritmo de Euclides:\n\nEl MCD de {num1} y {num2} es: {resultado}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa solo números enteros válidos.")

def ejecutar_criba_eratostenes():
    """Ejecuta y muestra el ejemplo de la Criba de Eratóstenes con entrada del usuario."""
    try:
        limite = simpledialog.askinteger("Entrada", "#! Ingresa un número límite para encontrar primos (ej: 50):", parent=None)
        if limite is None: return
        
        def criba_eratostenes(n):
            #! Se crea una lista de booleanos para marcar los números.
            #! Inicialmente, asumimos que todos los números son primos (True).
            primos = [True] * (n + 1)
            primos[0] = primos[1] = False #! Los números 0 y 1 no son primos, los marcamos como False.
            
            #! El bucle principal recorre los números desde 2 hasta la raíz cuadrada del límite.
            #! Si un número 'i' es primo, sus múltiplos no lo son.
            for i in range(2, int(n**0.5) + 1):
                #! Si 'i' aún está marcado como primo (True), procedemos a eliminar sus múltiplos.
                if primos[i]:
                    #! Este bucle interno marca todos los múltiplos de 'i' como no primos (False).
                    #! Comenzamos desde i*i porque los múltiplos más pequeños ya habrán sido marcados.
                    for multiplo in range(i*i, n + 1, i):
                        primos[multiplo] = False
            
            #! Finalmente, creamos una lista con los índices de los valores que quedaron en True.
            lista_primos = [i for i, es_primo in enumerate(primos) if es_primo]
            return lista_primos

        resultado = criba_eratostenes(limite)
        messagebox.showinfo("Resultado", f"#! Criba de Eratóstenes:\n\nNúmeros primos hasta {limite}:\n{resultado}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa solo números enteros válidos.")

def ejecutar_ordenamiento_seleccion():
    """Ejecuta y muestra el ejemplo de Ordenamiento por Selección con entrada del usuario."""
    try:
        entrada = simpledialog.askstring("Entrada", "#! Ingresa una lista de números separados por comas (ej: 64, 25, 12, 22):", parent=None)
        if entrada is None: return
        lista = [int(x.strip()) for x in entrada.split(',')]
        
        def selection_sort(arr):
            n = len(arr)
            #! Este bucle exterior recorre la lista para cada elemento que queremos ordenar.
            for i in range(n):
                #! Asumimos que el elemento en la posición 'i' es el más pequeño.
                min_idx = i
                #! Este bucle interior busca el elemento más pequeño en el resto de la lista (no ordenada).
                for j in range(i + 1, n):
                    if arr[j] < arr[min_idx]:
                        min_idx = j
                #! Si se encuentra un elemento más pequeño, se intercambian las posiciones.
                #! Esto asegura que el elemento más pequeño se mueve al inicio de la parte no ordenada.
                arr[i], arr[min_idx] = arr[min_idx], arr[i]
            return arr

        lista_ordenada = selection_sort(list(lista))
        messagebox.showinfo("Resultado", f"#! Ordenamiento por Selección:\n\nLista original: {lista}\nLista ordenada: {lista_ordenada}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa una lista de números válidos.")

def ejecutar_busqueda_binaria():
    """Ejecuta y muestra el ejemplo de Búsqueda Binaria con entrada del usuario."""
    try:
        entrada_lista = simpledialog.askstring("Entrada", "#! Ingresa una lista de números ORDENADOS separados por comas (ej: 11, 12, 22, 25):", parent=None)
        if entrada_lista is None: return
        lista = [int(x.strip()) for x in entrada_lista.split(',')]
        
        objetivo = simpledialog.askinteger("Entrada", "#! Ingresa el número que quieres buscar (ej: 22):", parent=None)
        if objetivo is None: return
        
        def binary_search(arr, target):
            #! Se definen los límites de búsqueda: 'low' para el inicio y 'high' para el final.
            low, high = 0, len(arr) - 1
            
            #! El bucle continúa mientras el rango de búsqueda sea válido (low <= high).
            while low <= high:
                #! Se calcula el índice del elemento central.
                mid = (low + high) // 2
                
                #! Se compara el valor central con el objetivo.
                if arr[mid] == target:
                    return mid #! Si coincide, hemos encontrado el elemento.
                elif arr[mid] < target:
                    #! Si el valor central es menor que el objetivo, el elemento debe estar en la mitad derecha.
                    #! Por lo tanto, movemos el límite inferior ('low') a la derecha del medio.
                    low = mid + 1
                else:
                    #! Si el valor central es mayor que el objetivo, el elemento debe estar en la mitad izquierda.
                    #! Movemos el límite superior ('high') a la izquierda del medio.
                    high = mid - 1
            #! Si el bucle termina, el elemento no está en la lista.
            return -1

        resultado = binary_search(lista, objetivo)
        if resultado != -1:
            msg = f"#! El número {objetivo} se encontró en el índice {resultado}."
        else:
            msg = f"#! El número {objetivo} no se encontró en la lista."
        messagebox.showinfo("Resultado", f"#! Búsqueda Binaria:\n\nLista: {lista}\nObjetivo: {objetivo}\n{msg}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa una lista de números válida y un objetivo numérico.")

def ejecutar_fibonacci():
    """Ejecuta y muestra el ejemplo de la Sucesión de Fibonacci con entrada del usuario."""
    try:
        limite = simpledialog.askinteger("Entrada", "#! Ingresa la cantidad de números de la secuencia a generar (ej: 10):", parent=None)
        if limite is None: return
        
        def fibonacci(n):
            #! Casos base: si el límite es 0 o 1, la secuencia es vacía o solo tiene un 0.
            if n <= 0: return []
            if n == 1: return [0]
            
            a, b = 0, 1 #! La secuencia de Fibonacci comienza con 0 y 1.
            resultado = [a, b]
            
            #! El bucle genera los siguientes 'n-2' números de la secuencia.
            for _ in range(n - 2):
                #! El siguiente número es la suma de los dos anteriores.
                a, b = b, a + b
                resultado.append(b)
            return resultado

        resultado = fibonacci(limite)
        messagebox.showinfo("Resultado", f"#! Sucesión de Fibonacci:\n\nLos primeros {limite} números son:\n{resultado}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa un número entero válido.")

def ejecutar_palindromos():
    """Ejecuta y muestra el ejemplo de Verificación de Palíndromos con entrada del usuario."""
    entrada = simpledialog.askstring("Entrada", "#! Ingresa la palabra o frase a verificar (ej: 'reconocer' o 'Ana lleva al oso la avellana'):", parent=None)
    if entrada is None: return
    
    def es_palindromo(s):
        #! Se elimina cualquier espacio en blanco y se convierte todo a minúsculas
        #! para que la comparación no distinga entre mayúsculas y minúsculas.
        s_limpia = s.replace(" ", "").lower()
        
        #! Se compara la cadena limpia con su versión invertida.
        #! La sintaxis s[::-1] es una forma muy eficiente en Python para invertir una cadena.
        return s_limpia == s_limpia[::-1]

    resultado = es_palindromo(entrada)
    msg = f"#! La cadena '{entrada}' {'Sí es un palíndromo' if resultado else 'No es un palíndromo'}."
    messagebox.showinfo("Resultado", f"#! Verificación de Palíndromos:\n\n{msg}")

def ejecutar_decimal_a_binario():
    """Ejecuta y muestra el ejemplo de Decimal a Binario con entrada del usuario."""
    try:
        num_decimal = simpledialog.askinteger("Entrada", "#! Ingresa el número decimal a convertir (ej: 25):", parent=None)
        if num_decimal is None: return
        
        def decimal_a_binario(n):
            #! Si el número es 0, su representación binaria es "0".
            if n == 0:
                return "0"
            
            binario = ""
            #! Este bucle se basa en el método de "divisiones sucesivas".
            #! Dividimos el número entre 2 y guardamos el residuo.
            while n > 0:
                #! El residuo de la división por 2 (0 o 1) es el siguiente dígito binario.
                #! Lo agregamos al inicio de la cadena 'binario' para que el resultado sea correcto.
                binario = str(n % 2) + binario
                #! El número se divide por 2 para la siguiente iteración.
                n //= 2
            return binario

        resultado = decimal_a_binario(num_decimal)
        messagebox.showinfo("Resultado", f"#! Decimal a Binario:\n\nEl número decimal {num_decimal} en binario es: {resultado}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa un número entero válido.")

def ejecutar_numeros_armstrong():
    """Ejecuta y muestra el ejemplo de Números Armstrong con entrada del usuario."""
    try:
        num_ejemplo = simpledialog.askinteger("Entrada", "#! Ingresa un número para verificar si es Armstrong (ej: 153):", parent=None)
        if num_ejemplo is None: return
        
        def es_armstrong(n):
            if n < 0: return False
            
            n_str = str(n)
            num_digitos = len(n_str)
            
            #! Se calcula la suma de los dígitos elevados a la potencia del número de dígitos.
            #! La fórmula es: digito1^N + digito2^N + ... = Número Original
            suma_potencias = sum(int(digito) ** num_digitos for digito in n_str)
            
            #! Se compara la suma calculada con el número original para verificar si es un número Armstrong.
            return suma_potencias == n

        es_armstrong_res = es_armstrong(num_ejemplo)
        msg = f"{num_ejemplo} {'es' if es_armstrong_res else 'no es'} un número Armstrong."
        messagebox.showinfo("Resultado", f"#! Números Armstrong:\n\n{msg}")
    except (ValueError, TypeError):
        messagebox.showerror("Error", "#! Por favor, ingresa un número entero válido.")

# Diccionario que mapea el nombre del algoritmo a su función de ejecución.
EJEMPLOS_MAP = {
    "Algoritmo de Euclides": ejecutar_mcd_euclides,
    "Criba de Eratóstenes": ejecutar_criba_eratostenes,
    "Ordenamiento por Selección": ejecutar_ordenamiento_seleccion,
    "Búsqueda Binaria": ejecutar_busqueda_binaria,
    "Sucesión de Fibonacci": ejecutar_fibonacci,
    "Verificación de Palíndromos": ejecutar_palindromos,
    "Decimal a Binario": ejecutar_decimal_a_binario,
    "Números Armstrong": ejecutar_numeros_armstrong
}

# --- Sección de Datos: Información de Algoritmos ---
ALGORITMOS = {
    "Algoritmo de Euclides": {
        "historia": """
#! El Algoritmo de Euclides, uno de los más antiguos, se encuentra en "Los Elementos" de Euclides, alrededor del año 300 a.C. #! Se utiliza para encontrar el máximo común divisor (MCD) de dos números. #! Su método se basa en el principio de que el MCD no cambia si el número más grande se reemplaza por el residuo de la división.
        """,
        "codigo": """
# Algoritmo de Euclides (MCD)
#! Este algoritmo utiliza un bucle 'while' para reducir los números
#! hasta encontrar el MCD.
def mcd_euclides(a, b):
    #! Este bucle se ejecuta mientras el segundo número (b) no sea cero.
    #! La lógica se basa en el hecho de que el MCD(a, b) es igual a MCD(b, a % b).
    while b:
        #! Se usa una asignación múltiple: el nuevo 'a' es el viejo 'b',
        #! y el nuevo 'b' es el residuo de la división (a % b).
        a, b = b, a % b
    #! Cuando el residuo es cero, el valor de 'a' es el MCD.
    return a
        """
    },
    "Criba de Eratóstenes": {
        "historia": """
#! La Criba de Eratóstenes fue ideada por el matemático griego Eratóstenes de Cirene (c. 276–194 a.C.). #! Es un algoritmo eficiente para encontrar todos los números primos hasta un límite dado. #! La técnica consiste en eliminar repetidamente los múltiplos de cada número primo, comenzando por el 2, marcando los números que no son primos.
        """,
        "codigo": """
# Criba de Eratóstenes
#! Encuentra todos los números primos hasta un número 'n'.
def criba_eratostenes(n):
    #! Se crea una lista de booleanos para marcar los números.
    #! Inicialmente, asumimos que todos los números son primos (True).
    primos = [True] * (n + 1)
    primos[0] = primos[1] = False #! Los números 0 y 1 no son primos, los marcamos como False.
    
    #! El bucle principal recorre los números desde 2 hasta la raíz cuadrada del límite.
    #! Si un número 'i' es primo, sus múltiplos no lo son.
    for i in range(2, int(n**0.5) + 1):
        #! Si 'i' aún está marcado como primo (True), procedemos a eliminar sus múltiplos.
        if primos[i]:
            #! Este bucle interno marca todos los múltiplos de 'i' como no primos (False).
            #! Comenzamos desde i*i porque los múltiplos más pequeños ya habrán sido marcados.
            for multiplo in range(i*i, n + 1, i):
                primos[multiplo] = False
    
    #! Finalmente, creamos una lista con los índices de los valores que quedaron en True.
    lista_primos = [i for i, es_primo in enumerate(primos) if es_primo]
    return lista_primos
        """
    },
    "Ordenamiento por Selección": {
        "historia": """
#! El Ordenamiento por Selección (Selection Sort) es uno de los algoritmos de ordenamiento más sencillos. #! Su lógica divide la lista en una parte ordenada y una no ordenada. #! En cada paso, encuentra el elemento más pequeño en la parte no ordenada y lo intercambia con el primer elemento de esa parte.
        """,
        "codigo": """
# Ordenamiento por Selección (Selection Sort)
#! Ordena una lista buscando repetidamente el elemento más pequeño
#! y colocándolo en la posición correcta.
def selection_sort(arr):
    n = len(arr)
    #! Este bucle exterior recorre la lista para cada elemento que queremos ordenar.
    for i in range(n):
        #! Asumimos que el elemento en la posición 'i' es el más pequeño.
        min_idx = i
        #! Este bucle interior busca el elemento más pequeño en el resto de la lista (no ordenada).
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        #! Si se encuentra un elemento más pequeño, se intercambian las posiciones.
        #! Esto asegura que el elemento más pequeño se mueve al inicio de la parte no ordenada.
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
        """
    },
    "Búsqueda Binaria": {
        "historia": """
#! La Búsqueda Binaria es un algoritmo de búsqueda muy rápido, pero su uso requiere que el array esté previamente ordenado. #! Su lógica se basa en el principio de "divide y vencerás": en cada paso, el algoritmo elimina la mitad del espacio de búsqueda, lo que reduce drásticamente el número de comparaciones necesarias.
        """,
        "codigo": """
# Búsqueda Binaria
#! La función busca un 'target' en un array 'arr' ordenado y devuelve su índice.
def binary_search(arr, target):
    #! Se definen los límites de búsqueda: 'low' para el inicio y 'high' para el final.
    low, high = 0, len(arr) - 1
    
    #! El bucle continúa mientras el rango de búsqueda sea válido (low <= high).
    while low <= high:
        #! Se calcula el índice del elemento central.
        mid = (low + high) // 2
        
        #! Se compara el valor central con el objetivo.
        if arr[mid] == target:
            return mid #! Si coincide, hemos encontrado el elemento.
        elif arr[mid] < target:
            #! Si el valor central es menor que el objetivo, el elemento debe estar en la mitad derecha.
            #! Por lo tanto, movemos el límite inferior ('low') a la derecha del medio.
            low = mid + 1
        else:
            #! Si el valor central es mayor que el objetivo, el elemento debe estar en la mitad izquierda.
            #! Movemos el límite superior ('high') a la izquierda del medio.
            high = mid - 1
    #! Si el bucle termina, el elemento no está en la lista.
    return -1
        """
    },
    "Sucesión de Fibonacci": {
        "historia": """
#! La Sucesión de Fibonacci es una serie de números donde cada número es la suma de los dos anteriores, comenzando con 0 y 1. #! Fue introducida en el mundo occidental por el matemático italiano Leonardo de Pisa, apodado Fibonacci, en su libro "Liber Abaci" en 1202.
        """,
        "codigo": """
# Sucesión de Fibonacci (Iterativa)
#! Genera la secuencia de Fibonacci de forma iterativa, sin recursión.
def fibonacci(n):
    #! Casos base: si el límite es 0 o 1, la secuencia es vacía o solo tiene un 0.
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    a, b = 0, 1 #! La secuencia de Fibonacci comienza con 0 y 1.
    resultado = [a, b]
    
    #! El bucle genera los siguientes 'n-2' números de la secuencia.
    for _ in range(n - 2):
        #! El siguiente número es la suma de los dos anteriores.
        a, b = b, a + b
        resultado.append(b)
    return resultado
        """
    },
    "Verificación de Palíndromos": {
        "historia": """
#! Un Palíndromo es una palabra, frase o número que se lee igual de izquierda a derecha que de derecha a izquierda. #! La palabra proviene del griego "palin dromos" ("volver a recorrer"). #! La verificación de palíndromos es un ejercicio común para practicar la manipulación de cadenas de texto y bucles.
        """,
        "codigo": """
# Verificación de Palíndromos
#! La función toma una cadena 's' y determina si es un palíndromo.
def es_palindromo(s):
    #! Se elimina cualquier espacio en blanco y se convierte todo a minúsculas
    #! para que la comparación no distinga entre mayúsculas y minúsculas.
    s_limpia = s.replace(" ", "").lower()
    
    #! Se compara la cadena limpia con su versión invertida.
    #! La sintaxis s[::-1] es una forma muy eficiente en Python para invertir una cadena.
    return s_limpia == s_limpia[::-1]
        """
    },
    "Decimal a Binario": {
        "historia": """
#! La conversión entre sistemas numéricos es fundamental en la informática. #! El sistema decimal (base 10) es el que usamos a diario, mientras que el sistema binario (base 2) es el lenguaje de las computadoras. #! Convertir un número decimal a binario es un proceso simple que usa la división sucesiva por 2 y los residuos.
        """,
        "codigo": """
# Convertir Decimal a Binario
#! La función toma un número decimal 'n' y devuelve su representación
#! binaria en una cadena.
def decimal_a_binario(n):
    #! Si el número es 0, su representación binaria es "0".
    if n == 0:
        return "0"
    
    binario = ""
    #! Este bucle se basa en el método de "divisiones sucesivas".
    #! Dividimos el número entre 2 y guardamos el residuo.
    while n > 0:
        #! El residuo de la división por 2 (0 o 1) es el siguiente dígito binario.
        #! Lo agregamos al inicio de la cadena 'binario' para que el resultado sea correcto.
        binario = str(n % 2) + binario
        #! El número se divide por 2 para la siguiente iteración.
        n //= 2
    return binario
        """
    },
    "Números Armstrong": {
        "historia": """
#! Un Número Armstrong (o narcisista) es un número que es igual a la suma de sus propios dígitos elevados a la potencia del número de dígitos. #! Por ejemplo, 153 es un número Armstrong porque 1³ + 5³ + 3³ = 153. #! Este es un problema matemático recreativo para practicar la descomposición de números.
        """,
        "codigo": """
# Verificación de Números Armstrong
#! La función toma un número 'n' y verifica si es un número Armstrong.
def es_armstrong(n):
    if n < 0:
        return False
    
    n_str = str(n)
    num_digitos = len(n_str)
    
    #! Se calcula la suma de los dígitos elevados a la potencia del número de dígitos.
    #! La fórmula es: digito1^N + digito2^N + ... = Número Original
    suma_potencias = sum(int(digito) ** num_digitos for digito in n_str)
    
    #! Se compara la suma calculada con el número original para verificar si es un número Armstrong.
    return suma_potencias == n
        """
    }
}

# --- Sección de Funciones de la Interfaz Gráfica ---

def on_enter(e):
    e.widget['background'] = '#2980b9'  # Cambia el color del botón

def on_leave(e):
    e.widget['background'] = '#3498db'  # Restaura el color original

def ejecutar_ejemplo(algoritmo):
    """Ejecuta la función de ejemplo del algoritmo seleccionado."""
    ejecutar_func = EJEMPLOS_MAP.get(algoritmo)
    if ejecutar_func:
        ejecutar_func()

def mostrar_info(algoritmo):
    """Muestra la historia, el código y un botón para ejecutar el ejemplo."""
    info = ALGORITMOS.get(algoritmo)
    if info:
        historia = textwrap.fill(info["historia"].strip(), width=70)
        codigo = info["codigo"].strip()
        
        info_window = tk.Toplevel()
        info_window.title(algoritmo)
        info_window.geometry("650x650")
        info_window.configure(bg="#f9f9f9")
        
        main_frame = tk.Frame(info_window, padx=25, pady=25, bg="#f9f9f9")
        main_frame.pack(expand=True, fill='both')

        title_label = tk.Label(main_frame, text=algoritmo, font=("Helvetica", 20, "bold"), fg="#2c3e50", bg="#f9f9f9")
        title_label.pack(pady=(0, 15))

        historia_frame = tk.LabelFrame(main_frame, text="Historia y Contexto", font=("Helvetica", 14, "bold"), fg="#34495e", bg="#ecf0f1", padx=10, pady=10)
        historia_frame.pack(fill='x', pady=10)
        historia_text = tk.Label(historia_frame, text=historia, justify=tk.LEFT, font=("Helvetica", 12), wraplength=550, bg="#ecf0f1")
        historia_text.pack()
        
        codigo_frame = tk.LabelFrame(main_frame, text="Código de Ejemplo", font=("Helvetica", 14, "bold"), fg="#34495e", bg="#ecf0f1", padx=10, pady=10)
        codigo_frame.pack(fill='both', expand=True, pady=10)
        
        scroll_y = tk.Scrollbar(codigo_frame)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        codigo_text = tk.Text(codigo_frame, height=10, font=("Courier", 10), bg="#ecf0f1", bd=0, yscrollcommand=scroll_y.set)
        
        # Insertar el código con una etiqueta de color para los comentarios
        codigo_lines = codigo.split('\n')
        for line in codigo_lines:
            if line.strip().startswith('#!'):
                codigo_text.insert(tk.END, line + '\n', 'rojo')
            else:
                codigo_text.insert(tk.END, line + '\n')

        codigo_text.tag_config('rojo', foreground='red')
        codigo_text.config(state=tk.DISABLED)
        codigo_text.pack(expand=True, fill='both')
        
        scroll_y.config(command=codigo_text.yview)

        # Botón para ejecutar el ejemplo
        ejecutar_btn = tk.Button(main_frame, text="Ejecutar Ejemplo", font=("Helvetica", 14, "bold"),
                                 command=lambda alg=algoritmo: ejecutar_ejemplo(alg),
                                 bg="#27ae60", fg="white", relief="flat", padx=10, pady=5)
        ejecutar_btn.pack(pady=15)
        ejecutar_btn.bind("<Enter>", lambda e: ejecutar_btn.config(bg="#229954"))
        ejecutar_btn.bind("<Leave>", lambda e: ejecutar_btn.config(bg="#27ae60"))

# --- Sección Principal del Programa ---

def main():
    """Función principal para configurar la ventana y los botones."""
    root = tk.Tk()
    root.title("Algoritmos Clásicos")
    root.geometry("600x500")
    root.configure(bg="#f4f4f4")

    main_frame = tk.Frame(root, bg="#f4f4f4")
    main_frame.pack(expand=True, pady=20)

    label_title = tk.Label(main_frame, text=" Algoritmos Clásicos", font=("Helvetica", 24, "bold"), bg="#f4f4f4", fg="#333")
    label_title.pack(pady=(0, 30))
    
    for nombre in ALGORITMOS.keys():
        btn = tk.Button(main_frame, text=nombre, font=("Helvetica", 14, "bold"), 
                        command=lambda n=nombre: mostrar_info(n),
                        width=25, height=2, bd=0, relief="flat", bg="#3498db", fg="white")
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn.pack(pady=8)
    
    root.mainloop()

if __name__ == "__main__":
    main()