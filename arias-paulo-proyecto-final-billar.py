# Programa Juego de Billar (Proyecto Final IPRO Grupo 66) (28/11/2026) 
# Por: Paulo José Arias Castro

# Enlace de la página (Hecha mediante v0.app): https://juego-de-billar-proyecto-ipro-paulo.vercel.app/

# Comando para instalar Pygame: py -m pip install pygame-ce

import pygame
import math
import random
import hashlib
import re
import os

pygame.init()

ANCHO = 1100
ALTO = 720
PANTALLA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de Billar")
RELOJ = pygame.time.Clock()

BLANCO = (245, 245, 245)
NEGRO = (15, 15, 15)
VERDE = (35, 115, 70)
VERDE_MESA = (20, 105, 60)
MADERA = (115, 65, 35)
DORADO = (220, 175, 70)
GRIS = (80, 80, 80)
AZUL = (70, 130, 210)
ROJO = (210, 65, 65)

FUENTE = pygame.font.SysFont("arial", 28)
FUENTE_PEQUENA = pygame.font.SysFont("arial", 20)
FUENTE_GRANDE = pygame.font.SysFont("arial", 44)

ARCHIVO_USUARIOS = "usuarios_billar.txt"

MESA = pygame.Rect(100, 125, 900, 480)
RADIO = 13
TAMANO_CELDA = 20
FILAS_MATRIZ = MESA.height // TAMANO_CELDA
COLUMNAS_MATRIZ = MESA.width // TAMANO_CELDA
TRONERAS = [(MESA.left, MESA.top), (MESA.centerx, MESA.top), (MESA.right, MESA.top), (MESA.left, MESA.bottom), (MESA.centerx, MESA.bottom), (MESA.right, MESA.bottom)]


def dibujar_texto(texto, fuente, color, x, y, centrado=True):
    superficie = fuente.render(str(texto), True, color)
    rectangulo = superficie.get_rect()
    if centrado:
        rectangulo.center = (x, y)
    else:
        rectangulo.topleft = (x, y)
    PANTALLA.blit(superficie, rectangulo)


def dibujar_boton(texto, rectangulo, color=VERDE, color_texto=BLANCO):
    pygame.draw.rect(PANTALLA, color, rectangulo, border_radius=10)
    pygame.draw.rect(PANTALLA, BLANCO, rectangulo, 2, border_radius=10)
    dibujar_texto(texto, FUENTE, color_texto, rectangulo.centerx, rectangulo.centery)


def validar_usuario(usuario):
    return re.fullmatch(r"[A-Za-z0-9_]{3,20}", usuario) is not None


def validar_correo(correo):
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.fullmatch(patron, correo) is not None


def validar_contrasena(contrasena):
    return len(contrasena) >= 6


def calcular_hash(contrasena, sal):
    texto = sal + contrasena
    return hashlib.sha256(texto.encode()).hexdigest()


def cargar_usuarios():
    usuarios = []
    if os.path.exists(ARCHIVO_USUARIOS):
        archivo = open(ARCHIVO_USUARIOS, "r", encoding="utf-8")
        for linea in archivo:
            datos = linea.strip().split("|")
            if len(datos) == 4:
                usuarios.append(datos)
        archivo.close()
    return usuarios


def guardar_usuarios(usuarios):
    archivo = open(ARCHIVO_USUARIOS, "w", encoding="utf-8")
    for usuario in usuarios:
        archivo.write(usuario[0] + "|" + usuario[1] + "|" + usuario[2] + "|" + usuario[3] + "\n")
    archivo.close()


def registrar_usuario(usuarios):
    usuario = pedir_texto("Registro", "Nombre de usuario (3 a 20 caracteres)")
    if usuario == "":
        return "Registro cancelado"
    if not validar_usuario(usuario):
        return "Usa letras, números o guion bajo, entre 3 y 20 caracteres"
    for datos in usuarios:
        if datos[0] == usuario:
            return "Ese usuario ya existe"
    correo = pedir_texto("Registro", "Correo electrónico")
    if correo == "":
        return "Registro cancelado"
    if not validar_correo(correo):
        return "El correo no tiene un formato válido"
    for datos in usuarios:
        if datos[1] == correo:
            return "Ese correo ya está registrado"
    contrasena = pedir_texto("Registro", "Contraseña de mínimo 6 caracteres", ocultar=True)
    if contrasena == "":
        return "Registro cancelado"
    if not validar_contrasena(contrasena):
        return "La contraseña debe tener mínimo 6 caracteres"
    sal = hashlib.sha256(str(random.random()).encode()).hexdigest()[:16]
    contrasena_hash = calcular_hash(contrasena, sal)
    usuarios.append([usuario, correo, sal, contrasena_hash])
    guardar_usuarios(usuarios)
    return "Registro exitoso"


def iniciar_sesion(usuarios):
    intentos = 0
    while intentos < 3:
        usuario = pedir_texto("Inicio de sesión", "Nombre de usuario")
        if usuario == "":
            return "Inicio cancelado"
        contrasena = pedir_texto("Inicio de sesión", "Contraseña", ocultar=True)
        if contrasena == "":
            return "Inicio cancelado"
        encontrado = False
        for datos in usuarios:
            if datos[0] == usuario:
                hash_ingresado = calcular_hash(contrasena, datos[2])
                if hash_ingresado == datos[3]:
                    encontrado = True
        if encontrado:
            return usuario
        intentos = intentos + 1
        if intentos < 3:
            mostrar_mensaje("Acceso", "Datos incorrectos, intentos restantes: " + str(3 - intentos))
    return "Límite de intentos alcanzado"


def pedir_texto(titulo, mensaje, ocultar=False):
    entrada = ""
    activo = True
    while activo:
        PANTALLA.fill((25, 30, 35))
        dibujar_texto(titulo, FUENTE_GRANDE, DORADO, ANCHO // 2, 150)
        dibujar_texto(mensaje, FUENTE, BLANCO, ANCHO // 2, 240)
        pygame.draw.rect(PANTALLA, BLANCO, (300, 300, 500, 50), border_radius=8)
        texto_visible = "*" * len(entrada) if ocultar else entrada
        dibujar_texto(texto_visible, FUENTE, NEGRO, 315, 325, False)
        dibujar_texto("Enter para confirmar   Esc para cancelar", FUENTE_PEQUENA, BLANCO, ANCHO // 2, 400)
        pygame.display.flip()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    activo = False
                elif evento.key == pygame.K_ESCAPE:
                    return ""
                elif evento.key == pygame.K_BACKSPACE:
                    entrada = entrada[:-1]
                elif len(entrada) < 50 and evento.unicode.isprintable():
                    entrada = entrada + evento.unicode
        RELOJ.tick(30)
    return entrada


def mostrar_mensaje(titulo, mensaje):
    activo = True
    while activo:
        PANTALLA.fill((25, 30, 35))
        dibujar_texto(titulo, FUENTE_GRANDE, DORADO, ANCHO // 2, 180)
        dibujar_texto(mensaje, FUENTE, BLANCO, ANCHO // 2, 280)
        dibujar_texto("Pulsa cualquier tecla para continuar", FUENTE_PEQUENA, BLANCO, ANCHO // 2, 400)
        pygame.display.flip()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if evento.type == pygame.KEYDOWN or evento.type == pygame.MOUSEBUTTONDOWN:
                activo = False
        RELOJ.tick(30)


def pantalla_usuarios(usuarios):
    botones = [pygame.Rect(350, 280, 400, 60), pygame.Rect(350, 370, 400, 60), pygame.Rect(350, 460, 400, 60)]
    activo = True
    while activo:
        PANTALLA.fill((25, 30, 35))
        dibujar_texto("JUEGO DE BILLAR", FUENTE_GRANDE, DORADO, ANCHO // 2, 160)
        dibujar_boton("Registrar nuevo usuario", botones[0])
        dibujar_boton("Iniciar sesión", botones[1], AZUL)
        dibujar_boton("Salir", botones[2], ROJO)
        dibujar_texto("Selecciona una opción", FUENTE_PEQUENA, BLANCO, ANCHO // 2, 550)
        pygame.display.flip()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if botones[0].collidepoint(evento.pos):
                    mensaje = registrar_usuario(usuarios)
                    mostrar_mensaje("Registro", mensaje)
                elif botones[1].collidepoint(evento.pos):
                    resultado = iniciar_sesion(usuarios)
                    if resultado not in ["Inicio cancelado", "Límite de intentos alcanzado"]:
                        return resultado
                    mostrar_mensaje("Inicio de sesión", resultado)
                elif botones[2].collidepoint(evento.pos):
                    return "salir"
        RELOJ.tick(30)


def seleccionar_opcion(titulo, opciones):
    botones = []
    alto = 65
    inicio = 250
    for indice in range(len(opciones)):
        botones.append(pygame.Rect(350, inicio + indice * 85, 400, alto))
    activo = True
    while activo:
        PANTALLA.fill((25, 30, 35))
        dibujar_texto(titulo, FUENTE_GRANDE, DORADO, ANCHO // 2, 150)
        for indice in range(len(opciones)):
            dibujar_boton(opciones[indice], botones[indice])
        pygame.display.flip()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for indice in range(len(botones)):
                    if botones[indice].collidepoint(evento.pos):
                        return indice
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return -1
        RELOJ.tick(30)


def crear_matriz():
    matriz = []
    for fila in range(FILAS_MATRIZ):
        matriz.append([0] * COLUMNAS_MATRIZ)
    return matriz


def actualizar_matriz(matriz, bolas):
    for fila in range(FILAS_MATRIZ):
        for columna in range(COLUMNAS_MATRIZ):
            matriz[fila][columna] = 0
    for bola in bolas:
        if bola[5] == 1:
            columna = int((bola[0] - MESA.left) // TAMANO_CELDA)
            fila = int((bola[1] - MESA.top) // TAMANO_CELDA)
            if 0 <= fila < FILAS_MATRIZ and 0 <= columna < COLUMNAS_MATRIZ:
                matriz[fila][columna] = 16 if bola[4] == 0 else bola[4]


def posicion_libre_en_matriz(matriz, x, y):
    columna = int((x - MESA.left) // TAMANO_CELDA)
    fila = int((y - MESA.top) // TAMANO_CELDA)
    if fila < 0 or fila >= FILAS_MATRIZ or columna < 0 or columna >= COLUMNAS_MATRIZ:
        return False
    return matriz[fila][columna] == 0


def crear_bolas():
    bolas = []
    bolas.append([MESA.left + 220, MESA.centery, 0, 0, 0, 1, 0])
    posiciones = []

    for fila in range(5):
        for columna in range(fila + 1):
            x = MESA.right - 250 + fila * 27
            y = MESA.centery - fila * 13 + columna * 26
            posiciones.append([x, y])

    esquina_izquierda = random.choice([1, 2, 3, 4, 5, 6, 7])
    esquina_derecha = random.choice([9, 10, 11, 12, 13, 14, 15])
    numeros_disponibles = []

    for numero in range(1, 16):
        if numero != 8 and numero != esquina_izquierda and numero != esquina_derecha:
            numeros_disponibles.append(numero)

    random.shuffle(numeros_disponibles)
    numeros = [0] * 15
    numeros[4] = 8
    numeros[10] = esquina_izquierda
    numeros[14] = esquina_derecha

    indice_numero = 0
    for indice in range(15):
        if numeros[indice] == 0:
            numeros[indice] = numeros_disponibles[indice_numero]
            indice_numero = indice_numero + 1

    for indice in range(len(posiciones)):
        bolas.append([posiciones[indice][0], posiciones[indice][1], 0, 0, numeros[indice], 1, 0])

    return bolas


def color_bola(numero):
    colores = {
        1: (245, 205, 35),
        2: (35, 85, 200),
        3: (205, 35, 45),
        4: (125, 45, 160),
        5: (235, 115, 25),
        6: (30, 125, 65),
        7: (105, 35, 35),
        8: (15, 15, 15),
        9: (245, 205, 35),
        10: (35, 85, 200),
        11: (205, 35, 45),
        12: (125, 45, 160),
        13: (235, 115, 25),
        14: (30, 125, 65),
        15: (105, 35, 35)
    }
    return colores[numero]


def dibujar_bola(bola):
    x = int(bola[0])
    y = int(bola[1])
    numero = bola[4]
    if numero == 0:
        pygame.draw.circle(PANTALLA, BLANCO, (x, y), RADIO)
        color_numero = NEGRO
    elif numero == 8:
        pygame.draw.circle(PANTALLA, color_bola(numero), (x, y), RADIO)
        color_numero = BLANCO
    elif numero >= 9:
        pygame.draw.circle(PANTALLA, BLANCO, (x, y), RADIO)
        pygame.draw.line(PANTALLA, color_bola(numero), (x - 10, y), (x + 10, y), 8)
        color_numero = NEGRO
    else:
        pygame.draw.circle(PANTALLA, color_bola(numero), (x, y), RADIO)
        color_numero = BLANCO if numero in [2, 4, 6] else NEGRO
    pygame.draw.circle(PANTALLA, NEGRO, (x, y), RADIO, 1)
    if numero != 0:
        dibujar_texto(str(numero), FUENTE_PEQUENA, color_numero, x, y)


def dibujar_taco(bola_blanca, mouse_pos, tiro_activo, punto_inicio_tiro):
    x = bola_blanca[0]
    y = bola_blanca[1]
    if tiro_activo:
        dx = punto_inicio_tiro[0] - mouse_pos[0]
        dy = punto_inicio_tiro[1] - mouse_pos[1]
    else:
        dx = mouse_pos[0] - x
        dy = mouse_pos[1] - y
    angulo = math.atan2(dy, dx)
    direccion_x = math.cos(angulo)
    direccion_y = math.sin(angulo)
    punta = (int(x - direccion_x * 18), int(y - direccion_y * 18))
    extremo = (int(x - direccion_x * 115), int(y - direccion_y * 115))
    pygame.draw.line(PANTALLA, (125, 75, 40), extremo, punta, 7)
    pygame.draw.line(PANTALLA, (225, 195, 145), punta, (int(x - direccion_x * 25), int(y - direccion_y * 25)), 3)
    if not tiro_activo:
        objetivo = (int(x + direccion_x * 180), int(y + direccion_y * 180))
        pygame.draw.line(PANTALLA, (210, 210, 180), (int(x), int(y)), objetivo, 1)


def dibujar_mesa(bolas, nombres, puntos, turno, modo, fuerza, mouse_pos, tiro_activo, tiempo_espera, punto_inicio_tiro):
    PANTALLA.fill((25, 30, 35))
    pygame.draw.rect(PANTALLA, MADERA, (MESA.left - 35, MESA.top - 35, MESA.width + 70, MESA.height + 70), border_radius=25)
    pygame.draw.rect(PANTALLA, VERDE_MESA, MESA, border_radius=15)
    pygame.draw.rect(PANTALLA, DORADO, MESA, 5, border_radius=15)
    for tronera in TRONERAS:
        pygame.draw.circle(PANTALLA, NEGRO, tronera, 25)
    for bola in bolas:
        if bola[5] == 1:
            dibujar_bola(bola)
    if bolas[0][5] == 1 and not tiro_activo:
        dibujar_taco(bolas[0], mouse_pos, False, punto_inicio_tiro)
    elif bolas[0][5] == 1 and tiro_activo:
        dibujar_taco(bolas[0], mouse_pos, True, punto_inicio_tiro)
    dibujar_texto(nombres[0] + "  " + str(puntos[0]), FUENTE, BLANCO, 270, 55)
    dibujar_texto(nombres[1] + "  " + str(puntos[1]), FUENTE, BLANCO, 820, 55)
    dibujar_texto("Turno: " + nombres[turno], FUENTE, DORADO, ANCHO // 2, 65)
    if tiro_activo:
        pygame.draw.rect(PANTALLA, GRIS, (450, 640, 200, 20), border_radius=5)
        pygame.draw.rect(PANTALLA, DORADO, (450, 640, int(200 * fuerza / 100), 20), border_radius=5)
        dibujar_texto("Fuerza", FUENTE_PEQUENA, BLANCO, 550, 615)
    dibujar_texto("Haz clic en la bola blanca, arrastra hacia atrás y suelta para tirar   |   Esc: menú", FUENTE_PEQUENA, BLANCO, ANCHO // 2, 685)
    if tiempo_espera:
        dibujar_texto("La bola blanca vuelve a la mesa", FUENTE_PEQUENA, DORADO, ANCHO // 2, 635)


def distancia(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def actualizar_fisica(bolas):
    moviendo = False
    bolas_embocadas = []

    for bola in bolas:
        if bola[5] == 1:
            bola[0] = bola[0] + bola[2]
            bola[1] = bola[1] + bola[3]

            distancia_tronera = 10000
            for tronera in TRONERAS:
                distancia_actual = distancia(bola[0], bola[1], tronera[0], tronera[1])
                if distancia_actual < distancia_tronera:
                    distancia_tronera = distancia_actual

            if distancia_tronera <= 30:
                bola[5] = 0
                bola[2] = 0
                bola[3] = 0
                bolas_embocadas.append(bola[4])
            else:
                zona_tronera = distancia_tronera < 43

                if not zona_tronera:
                    if bola[0] <= MESA.left + RADIO:
                        bola[2] = abs(bola[2]) * 0.85
                        bola[0] = MESA.left + RADIO
                    elif bola[0] >= MESA.right - RADIO:
                        bola[2] = -abs(bola[2]) * 0.85
                        bola[0] = MESA.right - RADIO

                    if bola[1] <= MESA.top + RADIO:
                        bola[3] = abs(bola[3]) * 0.85
                        bola[1] = MESA.top + RADIO
                    elif bola[1] >= MESA.bottom - RADIO:
                        bola[3] = -abs(bola[3]) * 0.85
                        bola[1] = MESA.bottom - RADIO

                bola[2] = bola[2] * 0.985
                bola[3] = bola[3] * 0.985

                if abs(bola[2]) < 0.08:
                    bola[2] = 0
                if abs(bola[3]) < 0.08:
                    bola[3] = 0

                if abs(bola[2]) > 0.08 or abs(bola[3]) > 0.08:
                    moviendo = True

    for indice in range(len(bolas)):
        if bolas[indice][5] == 1:
            for otro in range(indice + 1, len(bolas)):
                if bolas[otro][5] == 1:
                    diferencia_x = bolas[otro][0] - bolas[indice][0]
                    diferencia_y = bolas[otro][1] - bolas[indice][1]
                    distancia_bolas = math.sqrt(diferencia_x ** 2 + diferencia_y ** 2)

                    if distancia_bolas < RADIO * 2 and distancia_bolas > 0:
                        normal_x = diferencia_x / distancia_bolas
                        normal_y = diferencia_y / distancia_bolas
                        velocidad_relativa = (bolas[indice][2] - bolas[otro][2]) * normal_x + (bolas[indice][3] - bolas[otro][3]) * normal_y

                        if velocidad_relativa > 0:
                            bolas[indice][2] = bolas[indice][2] - velocidad_relativa * normal_x
                            bolas[indice][3] = bolas[indice][3] - velocidad_relativa * normal_y
                            bolas[otro][2] = bolas[otro][2] + velocidad_relativa * normal_x
                            bolas[otro][3] = bolas[otro][3] + velocidad_relativa * normal_y

                        separacion = (RADIO * 2 - distancia_bolas) / 2
                        bolas[indice][0] = bolas[indice][0] - normal_x * separacion
                        bolas[indice][1] = bolas[indice][1] - normal_y * separacion
                        bolas[otro][0] = bolas[otro][0] + normal_x * separacion
                        bolas[otro][1] = bolas[otro][1] + normal_y * separacion

    return moviendo, bolas_embocadas


def verificar_troneras(bolas, jugador, puntos, modo):
    bola_negra = False
    blanca_en_tronera = False

    for bola in bolas:
        if bola[5] == 0:
            if bola[4] == 0:
                blanca_en_tronera = True
            elif bola[4] == 8:
                bola_negra = True
            else:
                puntos[jugador] = puntos[jugador] + bola[4]

    return bola_negra, blanca_en_tronera


def colocar_blanca(bolas):
    x = MESA.left + 220
    y = MESA.centery
    matriz = crear_matriz()
    actualizar_matriz(matriz, bolas)
    ocupado = True
    intentos = 0
    while ocupado and intentos < 500:
        ocupado = False
        if not posicion_libre_en_matriz(matriz, x, y):
            ocupado = True
        for indice in range(1, len(bolas)):
            bola = bolas[indice]
            if bola[5] == 1 and distancia(x, y, bola[0], bola[1]) < RADIO * 2.2:
                ocupado = True
        if ocupado:
            y = y + 25
            if y > MESA.bottom - 25:
                y = MESA.top + 25
                x = x + 25
            if x > MESA.right - 25:
                x = MESA.left + 25
            intentos = intentos + 1
    bolas[0][0] = x
    bolas[0][1] = y
    bolas[0][2] = 0
    bolas[0][3] = 0
    bolas[0][5] = 1


def todas_detenidas(bolas):
    for bola in bolas:
        if bola[5] == 1 and (abs(bola[2]) > 0.1 or abs(bola[3]) > 0.1):
            return False
    return True


def tiro_computadora(bolas, dificultad):
    blanca = bolas[0]
    mejor_puntaje = -100000
    mejor_angulo = 0
    mejor_fuerza = 7
    encontrados = False

    for indice in range(1, len(bolas)):
        objetivo = bolas[indice]
        if objetivo[5] == 1:
            for tronera in TRONERAS:
                dx_tronera = tronera[0] - objetivo[0]
                dy_tronera = tronera[1] - objetivo[1]
                distancia_tronera = math.sqrt(dx_tronera ** 2 + dy_tronera ** 2)
                if distancia_tronera > 0:
                    ux = dx_tronera / distancia_tronera
                    uy = dy_tronera / distancia_tronera
                    punto_impacto_x = objetivo[0] - ux * RADIO * 2
                    punto_impacto_y = objetivo[1] - uy * RADIO * 2
                    dx = punto_impacto_x - blanca[0]
                    dy = punto_impacto_y - blanca[1]
                    distancia_tiro = math.sqrt(dx ** 2 + dy ** 2)
                    angulo = math.atan2(dy, dx)
                    puntaje = 1000 - distancia_tiro - distancia_tronera * 0.25
                    if puntaje > mejor_puntaje:
                        mejor_puntaje = puntaje
                        mejor_angulo = angulo
                        mejor_fuerza = min(11, max(5, 4 + distancia_tiro / 100))
                        encontrados = True

    if not encontrados:
        return

    if dificultad == 0:
        mejor_angulo = mejor_angulo + random.uniform(-0.45, 0.45)
        mejor_fuerza = random.uniform(4, 7)
    elif dificultad == 1:
        mejor_angulo = mejor_angulo + random.uniform(-0.16, 0.16)
        mejor_fuerza = mejor_fuerza * random.uniform(0.85, 1.05)
    else:
        mejor_angulo = mejor_angulo + random.uniform(-0.035, 0.035)
        mejor_fuerza = min(12, mejor_fuerza * 1.05)

    blanca[2] = math.cos(mejor_angulo) * mejor_fuerza
    blanca[3] = math.sin(mejor_angulo) * mejor_fuerza


def partida(modo, dificultad, nombre_usuario):
    if modo == 0:
        nombre_jugador_2 = pedir_texto("Jugador 2", "Nombre del segundo jugador")
        if nombre_jugador_2 == "":
            nombre_jugador_2 = "Jugador 2"
        nombres = [nombre_usuario, nombre_jugador_2]
    elif modo == 1:
        nombres = [nombre_usuario, "Computadora"]
    else:
        nombres = [nombre_usuario, "Práctica"]

    bolas = crear_bolas()
    matriz_mesa = crear_matriz()
    actualizar_matriz(matriz_mesa, bolas)
    puntos = [0, 0]
    turno = 0
    fuerza = 0
    punto_inicio_tiro = (0, 0)
    tiro_activo = False
    moviendo = False
    bola_blanca_perdida = False
    salir = False
    resultado = ""
    esperando_computadora = False

    while not salir:
        mouse_pos = pygame.mouse.get_pos()
        actualizar_matriz(matriz_mesa, bolas)
        dibujar_mesa(bolas, nombres, puntos, turno, modo, fuerza, mouse_pos, tiro_activo, bola_blanca_perdida, punto_inicio_tiro)
        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                salir = True

            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                puede_jugar = modo != 1 or turno == 0
                if not moviendo and not tiro_activo and puede_jugar and bolas[0][5] == 1:
                    if distancia(evento.pos[0], evento.pos[1], bolas[0][0], bolas[0][1]) <= RADIO * 2.5:
                        tiro_activo = True
                        fuerza = 0
                        punto_inicio_tiro = evento.pos

            if evento.type == pygame.MOUSEMOTION and tiro_activo:
                fuerza = min(100, int(distancia(evento.pos[0], evento.pos[1], punto_inicio_tiro[0], punto_inicio_tiro[1])))

            if evento.type == pygame.MOUSEBUTTONUP and evento.button == 1 and tiro_activo:
                tiro_activo = False
                dx = punto_inicio_tiro[0] - evento.pos[0]
                dy = punto_inicio_tiro[1] - evento.pos[1]
                distancia_arrastre = math.sqrt(dx ** 2 + dy ** 2)

                if distancia_arrastre > 3:
                    angulo = math.atan2(dy, dx)
                    velocidad = 2 + fuerza / 10
                    if velocidad > 12:
                        velocidad = 12
                    bolas[0][2] = math.cos(angulo) * velocidad
                    bolas[0][3] = math.sin(angulo) * velocidad
                    moviendo = True

        if modo == 1 and turno == 1 and not moviendo and not tiro_activo and not salir:
            tiro_computadora(bolas, dificultad)
            moviendo = True

        if moviendo:
            moviendo, bolas_embocadas = actualizar_fisica(bolas)
            actualizar_matriz(matriz_mesa, bolas)

            for numero in bolas_embocadas:
                if numero == 0:
                    bola_blanca_perdida = True
                elif numero == 8:
                    if modo == 2:
                        resultado = "Práctica terminada: bola negra embocada"
                    elif puntos[turno] > puntos[1 - turno]:
                        resultado = nombres[turno] + " gana al introducir la bola negra"
                    elif puntos[turno] < puntos[1 - turno]:
                        resultado = nombres[1 - turno] + " gana: bola negra introducida"
                    else:
                        resultado = "Empate: ambos jugadores tienen la misma puntuación"
                    salir = True
                else:
                    puntos[turno] = puntos[turno] + numero

            if not moviendo and not salir:
                if bola_blanca_perdida:
                    colocar_blanca(bolas)
                    bola_blanca_perdida = False

                if modo == 2:
                    turno = 0
                else:
                    turno = 1 - turno

        if modo == 2 and sum(puntos) >= 100:
            resultado = "Práctica terminada: alcanzaste 100 puntos"
            salir = True

        bolas_restantes = 0
        for indice in range(1, len(bolas)):
            if bolas[indice][5] == 1:
                bolas_restantes = bolas_restantes + 1
        if modo == 2 and bolas_restantes == 0 and not moviendo:
            resultado = "Práctica terminada: no quedan bolas en la mesa"
            salir = True

        RELOJ.tick(60)

    if resultado == "":
        resultado = "Partida abandonada"
    mostrar_resultados(nombres, puntos, resultado)


def mostrar_resultados(nombres, puntos, resultado):
    botones = [pygame.Rect(350, 440, 400, 65), pygame.Rect(350, 530, 400, 65)]
    activo = True
    while activo:
        PANTALLA.fill((25, 30, 35))
        dibujar_texto("RESULTADOS", FUENTE_GRANDE, DORADO, ANCHO // 2, 130)
        dibujar_texto(resultado, FUENTE, BLANCO, ANCHO // 2, 230)
        dibujar_texto(nombres[0] + ": " + str(puntos[0]), FUENTE, BLANCO, ANCHO // 2, 300)
        dibujar_texto(nombres[1] + ": " + str(puntos[1]), FUENTE, BLANCO, ANCHO // 2, 350)
        dibujar_boton("Volver al menú", botones[0])
        dibujar_boton("Salir", botones[1], ROJO)
        pygame.display.flip()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if botones[0].collidepoint(evento.pos):
                    activo = False
                elif botones[1].collidepoint(evento.pos):
                    pygame.quit()
                    raise SystemExit
        RELOJ.tick(30)


def menu_juego(nombre_usuario):
    opciones = ["Jugador contra jugador", "Jugador contra computadora", "Modo práctica", "Cerrar sesión"]
    modo = seleccionar_opcion("Seleccionar modalidad", opciones)
    if modo == -1 or modo == 3:
        return
    dificultad = 1
    if modo != 0 and modo != 2:
        dificultad = seleccionar_opcion("Seleccionar dificultad", ["Fácil", "Medio", "Difícil"])
        if dificultad == -1:
            return
    if modo == 0:
        dificultad = 1
    partida(modo, dificultad, nombre_usuario)


def main():
    usuarios = cargar_usuarios()
    activo = True
    while activo:
        resultado = pantalla_usuarios(usuarios)
        if resultado == "salir":
            activo = False
        else:
            menu_juego(resultado)
    pygame.quit()


main()
