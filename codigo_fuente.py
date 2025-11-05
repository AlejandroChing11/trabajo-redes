def cifrado_cesar(texto, desplazamiento, modo='cifrar'):
    """
    Implementa el algoritmo de cifrado César
    
    Parámetros:
        texto (str): Texto a procesar
        desplazamiento (int): Número de posiciones a desplazar
        modo (str): 'cifrar' o 'descifrar'
    
    Retorna:
        str: Texto procesado
    """
    # Si es descifrado, invertir el desplazamiento
    if modo == 'descifrar':
        desplazamiento = -desplazamiento
    
    resultado = ""
    
    # Procesar cada carácter del texto
    for caracter in texto:
        # Verificar si es una letra mayúscula
        if caracter.isupper():
            # Convertir a número (A=0, B=1, ..., Z=25)
            indice = ord(caracter) - ord('A')
            # Aplicar desplazamiento con módulo 26
            nuevo_indice = (indice + desplazamiento) % 26
            # Convertir de vuelta a letra
            nuevo_caracter = chr(nuevo_indice + ord('A'))
            resultado += nuevo_caracter
        
        # Verificar si es una letra minúscula
        elif caracter.islower():
            indice = ord(caracter) - ord('a')
            nuevo_indice = (indice + desplazamiento) % 26
            nuevo_caracter = chr(nuevo_indice + ord('a'))
            resultado += nuevo_caracter
        
        # Si no es letra, mantener el carácter original
        else:
            resultado += caracter
    
    return resultado


def validar_desplazamiento(desplazamiento):
    """
    Valida que el desplazamiento esté en el rango correcto
    """
    if not isinstance(desplazamiento, int):
        raise ValueError("El desplazamiento debe ser un número entero")
    if desplazamiento < 1 or desplazamiento > 25:
        raise ValueError("El desplazamiento debe estar entre 1 y 25")
    return True


def menu_principal():
    """
    Interfaz de usuario para interactuar con el programa
    """
    print("=" * 50)
    print("SISTEMA DE CIFRADO CÉSAR")
    print("=" * 50)
    
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Cifrar mensaje")
        print("2. Descifrar mensaje")
        print("3. Ataque de fuerza bruta (probar todas las claves)")
        print("4. Salir")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == '1':
            texto = input("\nIngrese el texto a cifrar: ")
            try:
                desplazamiento = int(input("Ingrese el desplazamiento (1-25): "))
                validar_desplazamiento(desplazamiento)
                resultado = cifrado_cesar(texto, desplazamiento, 'cifrar')
                print(f"\nTexto cifrado: {resultado}")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif opcion == '2':
            texto = input("\nIngrese el texto a descifrar: ")
            try:
                desplazamiento = int(input("Ingrese el desplazamiento (1-25): "))
                validar_desplazamiento(desplazamiento)
                resultado = cifrado_cesar(texto, desplazamiento, 'descifrar')
                print(f"\nTexto descifrado: {resultado}")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif opcion == '3':
            texto = input("\nIngrese el texto cifrado: ")
            print("\n--- PROBANDO TODAS LAS CLAVES ---")
            for i in range(1, 26):
                resultado = cifrado_cesar(texto, i, 'descifrar')
                print(f"Clave {i:2d}: {resultado}")
        
        elif opcion == '4':
            print("\n¡Gracias por usar el sistema!")
            break
        
        else:
            print("\nOpción no válida. Intente nuevamente.")


# Función de prueba
def pruebas_unitarias():
    """
    Ejecuta pruebas para verificar el correcto funcionamiento
    """
    print("Ejecutando pruebas unitarias...\n")
    
    # Prueba 1: Cifrado básico
    texto1 = "HOLA MUNDO"
    cifrado1 = cifrado_cesar(texto1, 3, 'cifrar')
    descifrado1 = cifrado_cesar(cifrado1, 3, 'descifrar')
    print(f"Prueba 1 - Texto original: {texto1}")
    print(f"Prueba 1 - Cifrado: {cifrado1}")
    print(f"Prueba 1 - Descifrado: {descifrado1}")
    print(f"Prueba 1 - Estado: {'✓ PASÓ' if texto1 == descifrado1 else '✗ FALLÓ'}\n")
    
    # Prueba 2: Mayúsculas y minúsculas
    texto2 = "Python 2024"
    cifrado2 = cifrado_cesar(texto2, 5, 'cifrar')
    descifrado2 = cifrado_cesar(cifrado2, 5, 'descifrar')
    print(f"Prueba 2 - Texto original: {texto2}")
    print(f"Prueba 2 - Cifrado: {cifrado2}")
    print(f"Prueba 2 - Descifrado: {descifrado2}")
    print(f"Prueba 2 - Estado: {'✓ PASÓ' if texto2 == descifrado2 else '✗ FALLÓ'}\n")
    
    # Prueba 3: Caracteres especiales
    texto3 = "¡Hola, Mundo! ¿Cómo estás?"
    cifrado3 = cifrado_cesar(texto3, 7, 'cifrar')
    descifrado3 = cifrado_cesar(cifrado3, 7, 'descifrar')
    print(f"Prueba 3 - Texto original: {texto3}")
    print(f"Prueba 3 - Cifrado: {cifrado3}")
    print(f"Prueba 3 - Descifrado: {descifrado3}")
    print(f"Prueba 3 - Estado: {'✓ PASÓ' if texto3 == descifrado3 else '✗ FALLÓ'}\n")


if __name__ == "__main__":
    # Ejecutar pruebas
    pruebas_unitarias()
    
    # Iniciar menú interactivo
    print("\n" + "=" * 50 + "\n")
    menu_principal()